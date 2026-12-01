import os
from flask import Flask, render_template, session, g
from config import Config
from database import get_db, close_db, init_db, query_db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Register teardown
    app.teardown_appcontext(close_db)

    # Context processor for global template variables
    @app.context_processor
    def inject_globals():
        logged_in_user = None
        if 'user_id' in session:
            try:
                logged_in_user = query_db(
                    "SELECT id, name, email, role, target_entry, education FROM users WHERE id = %s",
                    (session['user_id'],),
                    one=True
                )
            except Exception:
                pass
        return {
            'app_name': app.config['APP_NAME'],
            'app_tagline': app.config['APP_TAGLINE'],
            'current_user': logged_in_user
        }

    # Register Blueprints
    from routes.auth import auth_bp
    from routes.main import main_bp
    from routes.quiz import quiz_bp
    from routes.dashboard import dashboard_bp
    from routes.chatbot import chatbot_bp
    from routes.admin import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(quiz_bp, url_prefix='/quiz')
    app.register_blueprint(dashboard_bp, url_prefix='/dashboard')
    app.register_blueprint(chatbot_bp, url_prefix='/chatbot')
    app.register_blueprint(admin_bp)

    # Custom Error Pages
    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('404.html'), 404

    @app.errorhandler(500)
    def internal_server_error(e):
        return render_template('500.html'), 500

    # Auto-initialize database schema and seeds
    with app.app_context():
        try:
            init_db()
        except Exception as e:
            print(f"[INIT] DB initialization check: {e}")

    return app

app = create_app()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5050))
    print(f"================================================================")
    print(f"  🇮🇳  JAI HIND KI SENA - DEFENCE ASPIRANT WEB APPLICATION  🇮🇳  ")
    print(f"  Serving on: http://127.0.0.1:{port}")
    print(f"  Admin: admin@jaihind.in / Admin@123")
    print(f"  Cadet: aspirant@jaihind.in / Cadet@123")
    print(f"================================================================")
    app.run(host='0.0.0.0', port=port, debug=True)
