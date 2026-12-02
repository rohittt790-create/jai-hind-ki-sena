from flask import Blueprint, render_template, request, redirect, url_for, session, flash, g
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from database import query_db

auth_bp = Blueprint('auth', __name__)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('auth.login', next=request.url))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('role') != 'admin':
            flash('Admin access credentials required.', 'danger')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if 'user_id' in session:
        return redirect(url_for('dashboard.index'))

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        phone = request.form.get('phone', '').strip()
        target_entry = request.form.get('target_entry', 'CDS')
        education = request.form.get('education', 'B.Tech / Engineering')

        # Form validation
        if not name or not email or not password:
            flash('Please fill in all mandatory fields.', 'danger')
            return render_template('auth/register.html')

        if password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return render_template('auth/register.html')

        if len(password) < 6:
            flash('Password should be at least 6 characters long.', 'danger')
            return render_template('auth/register.html')

        existing_user = query_db("SELECT id FROM users WHERE email = %s", (email,), one=True)
        if existing_user:
            flash('An account with this email address already exists. Please log in.', 'warning')
            return redirect(url_for('auth.login'))

        # Create new user
        pwd_hash = generate_password_hash(password)
        user_id = query_db(
            """
            INSERT INTO users (name, email, password_hash, phone, role, target_entry, education, physical_score, written_prep_percent)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (name, email, pwd_hash, phone, 'aspirant', target_entry, education, 50, 40),
            commit=True
        )

        # Initialize readiness tracker
        if user_id:
            query_db(
                """
                INSERT INTO readiness_tracker (user_id, physical_1600m, physical_pushups, physical_chinups, written_gk_status, written_math_status, written_eng_status, ssb_stage1_status, notes)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (user_id, 'Pending', 20, 4, 'In Progress', 'In Progress', 'In Progress', 'Not Started', 'Enrolled in Digital Indian Defence Information System preparation path.'),
                commit=True
            )

        flash('Jai Hind! Registration successful. You may now log in.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('auth/register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('dashboard.index'))

    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        if not email or not password:
            flash('Email and password are required.', 'danger')
            return render_template('auth/login.html')

        user = query_db("SELECT * FROM users WHERE email = %s", (email,), one=True)
        if user and check_password_hash(user['password_hash'], password):
            session.clear()
            session['user_id'] = user['id']
            session['name'] = user['name']
            session['email'] = user['email']
            session['role'] = user['role']
            session['target_entry'] = user['target_entry']

            flash(f"Welcome back, {user['name']}! Jai Hind 🇮🇳", 'success')
            next_page = request.args.get('next')
            if user['role'] == 'admin':
                return redirect(next_page or url_for('admin.index'))
            return redirect(next_page or url_for('dashboard.index'))
        else:
            flash('Invalid credentials. Please verify your email and password.', 'danger')

    return render_template('auth/login.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out successfully. Jai Hind!', 'info')
    return redirect(url_for('main.index'))
