from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from database import query_db
from routes.auth import login_required

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
@login_required
def index():
    user_id = session['user_id']
    user = query_db("SELECT * FROM users WHERE id = %s", (user_id,), one=True)
    
    # User's test history
    attempts = query_db(
        """
        SELECT a.*, c.title AS category_title
        FROM quiz_attempts a
        JOIN quiz_categories c ON a.category_id = c.id
        WHERE a.user_id = %s
        ORDER BY a.created_at DESC
        """,
        (user_id,)
    )

    # Readiness tracker
    readiness = query_db("SELECT * FROM readiness_tracker WHERE user_id = %s", (user_id,), one=True)
    if not readiness:
        query_db(
            """
            INSERT INTO readiness_tracker (user_id, physical_1600m, physical_pushups, physical_chinups, written_gk_status, written_math_status, written_eng_status, ssb_stage1_status, notes)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (user_id, 'Pending', 25, 6, 'In Progress', 'In Progress', 'In Progress', 'Not Started', 'Cadet training underway.'),
            commit=True
        )
        readiness = query_db("SELECT * FROM readiness_tracker WHERE user_id = %s", (user_id,), one=True)

    # Statistics calculation
    total_tests = len(attempts)
    avg_score = round(sum(a['percentage'] for a in attempts) / total_tests, 1) if total_tests > 0 else 0
    best_score = max((a['percentage'] for a in attempts), default=0)

    # Active notifications count
    active_notices_count = query_db(
        "SELECT COUNT(*) AS count FROM recruitment_notices WHERE status = 'Active'",
        one=True
    )['count']

    return render_template(
        'dashboard/index.html',
        user=user,
        attempts=attempts,
        readiness=readiness,
        total_tests=total_tests,
        avg_score=avg_score,
        best_score=best_score,
        active_notices_count=active_notices_count
    )

@dashboard_bp.route('/update-fitness', methods=['POST'])
@login_required
def update_fitness():
    user_id = session['user_id']
    run_time = request.form.get('run_time', '5 min 45 sec').strip()
    pushups = int(request.form.get('pushups', 30))
    chinups = int(request.form.get('chinups', 8))
    gk_status = request.form.get('gk_status', 'In Progress')
    math_status = request.form.get('math_status', 'In Progress')
    eng_status = request.form.get('eng_status', 'In Progress')
    ssb_status = request.form.get('ssb_status', 'Not Started')
    notes = request.form.get('notes', '').strip()

    # Calculate physical score out of 100
    score = 0
    if pushups >= 40: score += 40
    elif pushups >= 30: score += 30
    elif pushups >= 20: score += 20
    else: score += 10

    if chinups >= 10: score += 30
    elif chinups >= 6: score += 20
    elif chinups >= 4: score += 10
    else: score += 5

    # Run time score
    if '5 min' in run_time.lower(): score += 30
    elif '6 min' in run_time.lower(): score += 20
    else: score += 15

    query_db(
        """
        UPDATE readiness_tracker
        SET physical_1600m = %s, physical_pushups = %s, physical_chinups = %s,
            written_gk_status = %s, written_math_status = %s, written_eng_status = %s,
            ssb_stage1_status = %s, notes = %s
        WHERE user_id = %s
        """,
        (run_time, pushups, chinups, gk_status, math_status, eng_status, ssb_status, notes, user_id),
        commit=True
    )

    query_db("UPDATE users SET physical_score = %s WHERE id = %s", (score, user_id), commit=True)

    flash('Physical fitness and preparation tracker updated successfully!', 'success')
    return redirect(url_for('dashboard.index'))

@dashboard_bp.route('/update-profile', methods=['POST'])
@login_required
def update_profile():
    user_id = session['user_id']
    name = request.form.get('name', '').strip()
    phone = request.form.get('phone', '').strip()
    target_entry = request.form.get('target_entry', 'CDS')
    education = request.form.get('education', 'B.Tech / Engineering')

    if name:
        query_db(
            "UPDATE users SET name = %s, phone = %s, target_entry = %s, education = %s WHERE id = %s",
            (name, phone, target_entry, education, user_id),
            commit=True
        )
        session['name'] = name
        session['target_entry'] = target_entry
        flash('Cadet profile updated successfully.', 'success')
    else:
        flash('Name cannot be empty.', 'danger')

    return redirect(url_for('dashboard.index'))
