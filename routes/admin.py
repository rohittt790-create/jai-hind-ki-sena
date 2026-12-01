from flask import Blueprint, render_template, request, redirect, url_for, session, flash, jsonify
from database import query_db
from routes.auth import admin_required

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.before_request
def check_admin_access():
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Unauthorized. Admin credentials required to access the Headquarters panel.', 'danger')
        return redirect(url_for('auth.login'))

@admin_bp.route('/')
def index():
    user_count = query_db("SELECT COUNT(*) as count FROM users", one=True)['count']
    notice_count = query_db("SELECT COUNT(*) as count FROM recruitment_notices", one=True)['count']
    hero_count = query_db("SELECT COUNT(*) as count FROM heroes", one=True)['count']
    question_count = query_db("SELECT COUNT(*) as count FROM quiz_questions", one=True)['count']
    attempt_count = query_db("SELECT COUNT(*) as count FROM quiz_attempts", one=True)['count']
    
    avg_score_row = query_db("SELECT AVG(percentage) as avg_p FROM quiz_attempts", one=True)
    avg_score = round(avg_score_row['avg_p'], 1) if avg_score_row and avg_score_row['avg_p'] is not None else 0

    recent_users = query_db("SELECT * FROM users ORDER BY id DESC LIMIT 5")
    recent_attempts = query_db("""
        SELECT a.*, u.name as user_name, c.title as category_title
        FROM quiz_attempts a
        JOIN users u ON a.user_id = u.id
        JOIN quiz_categories c ON a.category_id = c.id
        ORDER BY a.id DESC LIMIT 5
    """)

    return render_template(
        'admin/index.html',
        user_count=user_count,
        notice_count=notice_count,
        hero_count=hero_count,
        question_count=question_count,
        attempt_count=attempt_count,
        avg_score=avg_score,
        recent_users=recent_users,
        recent_attempts=recent_attempts
    )

# ----------------- USERS -----------------
@admin_bp.route('/users')
def users_list():
    users = query_db("SELECT * FROM users ORDER BY id DESC")
    return render_template('admin/users.html', users=users)

@admin_bp.route('/users/toggle-role/<int:user_id>', methods=['POST'])
def toggle_user_role(user_id):
    if user_id == session.get('user_id'):
        flash('Cannot alter your own active admin session.', 'warning')
        return redirect(url_for('admin.users_list'))

    user = query_db("SELECT role FROM users WHERE id = %s", (user_id,), one=True)
    if user:
        new_role = 'admin' if user['role'] == 'aspirant' else 'aspirant'
        query_db("UPDATE users SET role = %s WHERE id = %s", (new_role, user_id), commit=True)
        flash(f'Role updated to {new_role.upper()} successfully.', 'success')
    return redirect(url_for('admin.users_list'))

@admin_bp.route('/users/delete/<int:user_id>', methods=['POST'])
def delete_user(user_id):
    if user_id == session.get('user_id'):
        flash('Cannot delete your own admin account.', 'danger')
        return redirect(url_for('admin.users_list'))

    query_db("DELETE FROM users WHERE id = %s", (user_id,), commit=True)
    flash('User record removed from database.', 'info')
    return redirect(url_for('admin.users_list'))

# ----------------- RECRUITMENT NOTICES -----------------
@admin_bp.route('/notices')
def notices_list():
    notices = query_db("SELECT * FROM recruitment_notices ORDER BY id DESC")
    return render_template('admin/notices.html', notices=notices)

@admin_bp.route('/notices/create', methods=['POST'])
def create_notice():
    title = request.form.get('title')
    force_branch = request.form.get('force_branch')
    entry_name = request.form.get('entry_name')
    age_min = float(request.form.get('age_min', 19))
    age_max = float(request.form.get('age_max', 25))
    qualification = request.form.get('qualification')
    application_start = request.form.get('application_start') or None
    application_end = request.form.get('application_end') or None
    official_link = request.form.get('official_link')
    status = request.form.get('status', 'Active')
    description = request.form.get('description', '')
    notification_type = request.form.get('notification_type', 'Officer Entry')

    query_db(
        """
        INSERT INTO recruitment_notices
        (title, force_branch, entry_name, age_min, age_max, qualification, application_start, application_end, official_link, status, description, notification_type)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """,
        (title, force_branch, entry_name, age_min, age_max, qualification, application_start, application_end, official_link, status, description, notification_type),
        commit=True
    )
    flash('New recruitment notification published successfully.', 'success')
    return redirect(url_for('admin.notices_list'))

@admin_bp.route('/notices/edit/<int:notice_id>', methods=['POST'])
def edit_notice(notice_id):
    title = request.form.get('title')
    force_branch = request.form.get('force_branch')
    entry_name = request.form.get('entry_name')
    age_min = float(request.form.get('age_min', 19))
    age_max = float(request.form.get('age_max', 25))
    qualification = request.form.get('qualification')
    application_start = request.form.get('application_start') or None
    application_end = request.form.get('application_end') or None
    official_link = request.form.get('official_link')
    status = request.form.get('status', 'Active')
    description = request.form.get('description', '')
    notification_type = request.form.get('notification_type', 'Officer Entry')

    query_db(
        """
        UPDATE recruitment_notices
        SET title = %s, force_branch = %s, entry_name = %s, age_min = %s, age_max = %s,
            qualification = %s, application_start = %s, application_end = %s,
            official_link = %s, status = %s, description = %s, notification_type = %s
        WHERE id = %s
        """,
        (title, force_branch, entry_name, age_min, age_max, qualification, application_start, application_end, official_link, status, description, notification_type, notice_id),
        commit=True
    )
    flash('Recruitment notification updated successfully.', 'success')
    return redirect(url_for('admin.notices_list'))

@admin_bp.route('/notices/delete/<int:notice_id>', methods=['POST'])
def delete_notice(notice_id):
    query_db("DELETE FROM recruitment_notices WHERE id = %s", (notice_id,), commit=True)
    flash('Recruitment notification deleted.', 'info')
    return redirect(url_for('admin.notices_list'))

# ----------------- HEROES -----------------
@admin_bp.route('/heroes')
def heroes_list():
    heroes = query_db("SELECT * FROM heroes ORDER BY id DESC")
    return render_template('admin/heroes.html', heroes=heroes)

@admin_bp.route('/heroes/create', methods=['POST'])
def create_hero():
    name = request.form.get('name')
    rank_title = request.form.get('rank_title')
    award = request.form.get('award')
    battle = request.form.get('battle')
    service_branch = request.form.get('service_branch')
    regiment = request.form.get('regiment')
    year = int(request.form.get('year', 1999))
    summary = request.form.get('summary')
    citation = request.form.get('citation')
    image_url = request.form.get('image_url') or '/static/img/hero-batra.svg'
    quote = request.form.get('quote')

    query_db(
        """
        INSERT INTO heroes (name, rank_title, award, battle, service_branch, regiment, year, summary, citation, image_url, quote)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """,
        (name, rank_title, award, battle, service_branch, regiment, year, summary, citation, image_url, quote),
        commit=True
    )
    flash('Hero record and citation added to Hall of Fame.', 'success')
    return redirect(url_for('admin.heroes_list'))

@admin_bp.route('/heroes/edit/<int:hero_id>', methods=['POST'])
def edit_hero(hero_id):
    name = request.form.get('name')
    rank_title = request.form.get('rank_title')
    award = request.form.get('award')
    battle = request.form.get('battle')
    service_branch = request.form.get('service_branch')
    regiment = request.form.get('regiment')
    year = int(request.form.get('year', 1999))
    summary = request.form.get('summary')
    citation = request.form.get('citation')
    image_url = request.form.get('image_url')
    quote = request.form.get('quote')

    query_db(
        """
        UPDATE heroes
        SET name = %s, rank_title = %s, award = %s, battle = %s, service_branch = %s,
            regiment = %s, year = %s, summary = %s, citation = %s, image_url = %s, quote = %s
        WHERE id = %s
        """,
        (name, rank_title, award, battle, service_branch, regiment, year, summary, citation, image_url, quote, hero_id),
        commit=True
    )
    flash('Hero profile updated successfully.', 'success')
    return redirect(url_for('admin.heroes_list'))

@admin_bp.route('/heroes/delete/<int:hero_id>', methods=['POST'])
def delete_hero(hero_id):
    query_db("DELETE FROM heroes WHERE id = %s", (hero_id,), commit=True)
    flash('Hero record removed.', 'info')
    return redirect(url_for('admin.heroes_list'))

# ----------------- QUESTIONS -----------------
@admin_bp.route('/questions')
def questions_list():
    categories = query_db("SELECT * FROM quiz_categories ORDER BY id ASC")
    cat_id = request.args.get('category_id')
    if cat_id:
        questions = query_db(
            """
            SELECT q.*, c.title as category_title
            FROM quiz_questions q
            JOIN quiz_categories c ON q.category_id = c.id
            WHERE q.category_id = %s
            ORDER BY q.id DESC
            """,
            (cat_id,)
        )
    else:
        questions = query_db(
            """
            SELECT q.*, c.title as category_title
            FROM quiz_questions q
            JOIN quiz_categories c ON q.category_id = c.id
            ORDER BY q.id DESC
            """
        )
    return render_template('admin/questions.html', questions=questions, categories=categories, selected_cat=cat_id)

@admin_bp.route('/questions/create', methods=['POST'])
def create_question():
    category_id = int(request.form.get('category_id'))
    question_text = request.form.get('question_text')
    option_a = request.form.get('option_a')
    option_b = request.form.get('option_b')
    option_c = request.form.get('option_c')
    option_d = request.form.get('option_d')
    correct_option = request.form.get('correct_option', 'A').upper()
    explanation = request.form.get('explanation', '')

    query_db(
        """
        INSERT INTO quiz_questions (category_id, question_text, option_a, option_b, option_c, option_d, correct_option, explanation)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """,
        (category_id, question_text, option_a, option_b, option_c, option_d, correct_option, explanation),
        commit=True
    )
    flash('Mock test question added successfully.', 'success')
    return redirect(url_for('admin.questions_list', category_id=category_id))

@admin_bp.route('/questions/delete/<int:q_id>', methods=['POST'])
def delete_question(q_id):
    query_db("DELETE FROM quiz_questions WHERE id = %s", (q_id,), commit=True)
    flash('Question removed from quiz bank.', 'info')
    return redirect(url_for('admin.questions_list'))
