from flask import Blueprint, render_template, request, redirect, url_for, session, flash, jsonify
from database import query_db
from routes.auth import login_required

quiz_bp = Blueprint('quiz', __name__)

@quiz_bp.route('/')
def list_quizzes():
    categories = query_db("""
        SELECT c.*, COUNT(q.id) AS question_count
        FROM quiz_categories c
        LEFT JOIN quiz_questions q ON c.id = q.category_id
        GROUP BY c.id
        ORDER BY c.id ASC
    """)
    return render_template('quiz/list.html', categories=categories)

@quiz_bp.route('/take/<int:category_id>')
def take_quiz(category_id):
    category = query_db("SELECT * FROM quiz_categories WHERE id = %s", (category_id,), one=True)
    if not category:
        flash('Requested mock test was not found.', 'danger')
        return redirect(url_for('quiz.list_quizzes'))

    questions = query_db(
        """
        SELECT id, question_text, option_a, option_b, option_c, option_d
        FROM quiz_questions
        WHERE category_id = %s
        ORDER BY id ASC
        """,
        (category_id,)
    )

    if not questions:
        flash('No questions have been configured for this mock test yet.', 'warning')
        return redirect(url_for('quiz.list_quizzes'))

    return render_template(
        'quiz/take.html',
        category=category,
        questions=questions,
        total_questions=len(questions)
    )

@quiz_bp.route('/submit/<int:category_id>', methods=['POST'])
def submit_quiz(category_id):
    category = query_db("SELECT * FROM quiz_categories WHERE id = %s", (category_id,), one=True)
    if not category:
        flash('Invalid quiz submission.', 'danger')
        return redirect(url_for('quiz.list_quizzes'))

    # Questions with correct options
    questions = query_db(
        "SELECT id, correct_option FROM quiz_questions WHERE category_id = %s ORDER BY id ASC",
        (category_id,)
    )
    total_marks = len(questions)
    score = 0
    time_taken = int(request.form.get('time_taken_seconds', 0))

    # User ID (if logged in, use real ID, else fallback to 2 or 1 for demo)
    user_id = session.get('user_id')
    if not user_id:
        # Check if cadet user exists
        cadet = query_db("SELECT id FROM users WHERE email = %s", ('aspirant@jaihind.in',), one=True)
        user_id = cadet['id'] if cadet else 1

    # Insert attempt record
    attempt_id = query_db(
        """
        INSERT INTO quiz_attempts (user_id, category_id, score, total_marks, percentage, time_taken_seconds, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        (user_id, category_id, 0, total_marks, 0.0, time_taken, 'Completed'),
        commit=True
    )

    # Evaluate each question
    for q in questions:
        q_id = q['id']
        selected = request.form.get(f'question_{q_id}')
        is_correct = 1 if (selected and selected.upper() == q['correct_option'].upper()) else 0
        if is_correct:
            score += 1

        query_db(
            """
            INSERT INTO quiz_responses (attempt_id, question_id, selected_option, is_correct)
            VALUES (%s, %s, %s, %s)
            """,
            (attempt_id, q_id, selected if selected else None, is_correct),
            commit=True
        )

    # Update attempt with final score & percentage
    percentage = round((score / total_marks * 100), 2) if total_marks > 0 else 0.0
    query_db(
        "UPDATE quiz_attempts SET score = %s, percentage = %s WHERE id = %s",
        (score, percentage, attempt_id),
        commit=True
    )

    # Update user written preparation percentage if logged in
    if session.get('user_id'):
        query_db(
            "UPDATE users SET written_prep_percent = %s WHERE id = %s",
            (int(percentage), session['user_id']),
            commit=True
        )

    flash(f"Test submitted successfully! Your score: {score}/{total_marks} ({percentage}%)", 'success')
    return redirect(url_for('quiz.result', attempt_id=attempt_id))

@quiz_bp.route('/result/<int:attempt_id>')
def result(attempt_id):
    attempt = query_db(
        """
        SELECT a.*, c.title AS category_title, c.force_tag, u.name AS user_name
        FROM quiz_attempts a
        JOIN quiz_categories c ON a.category_id = c.id
        JOIN users u ON a.user_id = u.id
        WHERE a.id = %s
        """,
        (attempt_id,),
        one=True
    )

    if not attempt:
        flash('Quiz result not found.', 'danger')
        return redirect(url_for('quiz.list_quizzes'))

    # Fetch question responses with correct answers and explanations
    responses = query_db(
        """
        SELECT q.id, q.question_text, q.option_a, q.option_b, q.option_c, q.option_d,
               q.correct_option, q.explanation, r.selected_option, r.is_correct
        FROM quiz_responses r
        JOIN quiz_questions q ON r.question_id = q.id
        WHERE r.attempt_id = %s
        ORDER BY q.id ASC
        """,
        (attempt_id,)
    )

    return render_template('quiz/result.html', attempt=attempt, responses=responses)
