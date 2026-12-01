from flask import Blueprint, render_template, request, jsonify
from database import query_db

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    # Fetch top 3 active recruitment notices
    notices = query_db(
        "SELECT * FROM recruitment_notices WHERE status = 'Active' ORDER BY id DESC LIMIT 3"
    )
    # Fetch 3 featured war heroes
    heroes = query_db(
        "SELECT * FROM heroes ORDER BY id ASC LIMIT 3"
    )
    # Fetch available mock tests
    categories = query_db(
        "SELECT * FROM quiz_categories ORDER BY id ASC LIMIT 3"
    )
    return render_template(
        'index.html',
        notices=notices,
        heroes=heroes,
        categories=categories
    )

@main_bp.route('/forces')
def forces():
    force_tab = request.args.get('branch', 'army').lower()
    return render_template('forces.html', current_tab=force_tab)

@main_bp.route('/recruitment')
def recruitment():
    filter_branch = request.args.get('branch', 'all')
    if filter_branch != 'all':
        notices = query_db(
            "SELECT * FROM recruitment_notices WHERE force_branch LIKE %s ORDER BY id DESC",
            (f"%{filter_branch}%",)
        )
    else:
        notices = query_db("SELECT * FROM recruitment_notices ORDER BY id DESC")
    return render_template('recruitment.html', notices=notices, selected_branch=filter_branch)

@main_bp.route('/eligibility')
def eligibility():
    return render_template('eligibility.html')

@main_bp.route('/api/check-eligibility', methods=['POST'])
def api_check_eligibility():
    data = request.get_json() or {}
    age = float(data.get('age', 21))
    gender = data.get('gender', 'male').lower()
    education = data.get('education', 'engineering').lower()
    percentage = float(data.get('percentage', 60))

    eligible_entries = []

    # 1. NDA (10+2)
    if 16.5 <= age <= 19.5 and education in ['12th_pcm', '12th_other']:
        eligible_entries.append({
            'name': 'National Defence Academy (NDA)',
            'branch': 'Tri-Services (Army, Navy, Air Force)',
            'type': 'Permanent Commission (10+2)',
            'description': '3 years training at Khadakwasla followed by 1 year at IMA/INA/AFA.',
            'exam': 'UPSC NDA & NA Exam (Written + SSB)',
            'link': 'https://upsc.gov.in'
        })

    # 2. CDS (Graduate / B.Tech)
    if 19.0 <= age <= 25.0 and education in ['engineering', 'any_graduate', 'post_graduate']:
        eligible_entries.append({
            'name': 'Combined Defence Services (CDS)',
            'branch': 'Army (IMA/OTA), Navy (INA), Air Force (AFA)',
            'type': 'Permanent & Short Service Commission',
            'description': 'Premier entry for university graduates. Engineers eligible for all 3 wings.',
            'exam': 'UPSC CDS Exam (Written + SSB)',
            'link': 'https://upsc.gov.in'
        })

    # 3. AFCAT (Graduate / Engineering)
    if 20.0 <= age <= 24.0 and percentage >= 60.0 and education in ['engineering', 'any_graduate']:
        eligible_entries.append({
            'name': 'Air Force Common Admission Test (AFCAT)',
            'branch': 'Indian Air Force',
            'type': 'Flying & Ground Duty (Tech/Non-Tech)',
            'description': 'Commissioned into fighter, transport, helicopter streams or aeronautical engineering.',
            'exam': 'AFCAT Online Exam + AFSB Interview',
            'link': 'https://careerindianairforce.cdac.in'
        })

    # 4. Indian Army TGC (Technical Graduate Course)
    if 20.0 <= age <= 27.0 and education == 'engineering' and gender == 'male':
        eligible_entries.append({
            'name': 'Army TGC (Technical Graduate Course)',
            'branch': 'Indian Army',
            'type': 'Permanent Commission (No Written Exam)',
            'description': 'Direct SSB call letter based on Engineering aggregate. Training at IMA Dehradun.',
            'exam': 'Direct SSB Shortlisting (No Written Exam)',
            'link': 'https://joinindianarmy.nic.in'
        })

    # 5. Army SSC Tech (Men & Women)
    if 20.0 <= age <= 27.0 and education == 'engineering':
        eligible_entries.append({
            'name': 'Army SSC (Tech) Entry',
            'branch': 'Indian Army',
            'type': 'Short Service Commission (Men & Women)',
            'description': 'Direct SSB call for male and female engineering degree holders. Training at OTA Chennai.',
            'exam': 'Direct SSB Shortlisting (No Written Exam)',
            'link': 'https://joinindianarmy.nic.in'
        })

    # 6. Navy B.Tech / Executive Entry
    if 19.5 <= age <= 25.0 and percentage >= 60.0 and education == 'engineering':
        eligible_entries.append({
            'name': 'Indian Navy SSC Officers (Tech & Logistics)',
            'branch': 'Indian Navy',
            'type': 'Executive & Engineering Branches',
            'description': 'Commissioning in Naval Architecture, Submarine, Marine, Electrical, or IT cadres.',
            'exam': 'Direct SSB Shortlisting (No Written Exam)',
            'link': 'https://joinindiannavy.gov.in'
        })

    # 7. Agniveer Scheme
    if 17.5 <= age <= 21.0:
        eligible_entries.append({
            'name': 'Agnipath Scheme (Agniveer)',
            'branch': 'Army / Navy / Air Force (Soldier / Sailor / Airman)',
            'type': '4-Year Dynamic Service + 25% Permanent Absorption',
            'description': 'Physical fitness rally, Common Entrance Exam (CEE) / Online Star examination.',
            'exam': 'Physical Rally & Written Exam',
            'link': 'https://joinindianarmy.nic.in'
        })

    # 8. Territorial Army (TA)
    if 18.0 <= age <= 42.0 and education in ['engineering', 'any_graduate', 'post_graduate']:
        eligible_entries.append({
            'name': 'Territorial Army (Non-Departmental Officers)',
            'branch': 'Indian Army (Territorial Force)',
            'type': 'Part-time Military Service for Gainfully Employed Citizens',
            'description': 'Serve the nation in uniform while retaining your civilian engineering / corporate career.',
            'exam': 'PIB Interview & SSB',
            'link': 'https://jointerritorialarmy.gov.in'
        })

    return jsonify({
        'eligible': True if eligible_entries else False,
        'count': len(eligible_entries),
        'entries': eligible_entries
    })

@main_bp.route('/heroes')
def heroes():
    all_heroes = query_db("SELECT * FROM heroes ORDER BY year ASC")
    return render_template('heroes.html', heroes=all_heroes)

@main_bp.route('/heroes/<int:hero_id>')
def hero_detail(hero_id):
    hero = query_db("SELECT * FROM heroes WHERE id = %s", (hero_id,), one=True)
    if not hero:
        return render_template('404.html'), 404
    other_heroes = query_db("SELECT id, name, rank_title, award, service_branch, image_url FROM heroes WHERE id != %s LIMIT 3", (hero_id,))
    return render_template('hero_detail.html', hero=hero, other_heroes=other_heroes)

@main_bp.route('/fitness')
def fitness():
    return render_template('fitness.html')

@main_bp.route('/training-and-bases')
def training_and_bases():
    tab = request.args.get('tab', 'training')
    return render_template('training_and_bases.html', active_tab=tab)

@main_bp.route('/about')
def about():
    return render_template('about.html')
