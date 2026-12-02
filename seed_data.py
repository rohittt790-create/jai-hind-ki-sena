"""
Seed script for Digital Indian Defence Information System.
Populates admin user, sample cadet, recruitment notices, war heroes, and mock test questions.
"""
from werkzeug.security import generate_password_hash
from database import query_db

def seed_all():
    print("[SEED] Starting database seeding...")
    
    # 1. Admin and Cadet Users
    admin_hash = generate_password_hash('Admin@123')
    cadet_hash = generate_password_hash('Cadet@123')

    query_db(
        """
        INSERT INTO users (name, email, password_hash, phone, role, target_entry, education, physical_score, written_prep_percent)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """,
        ('Commander Admin', 'admin@jaihind.in', admin_hash, '9876543210', 'admin', 'Headquarters', 'M.Tech / Defence Studies', 100, 100),
        commit=True
    )

    cadet_id = query_db(
        """
        INSERT INTO users (name, email, password_hash, phone, role, target_entry, education, physical_score, written_prep_percent)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """,
        ('Cadet Rahul Sharma', 'aspirant@jaihind.in', cadet_hash, '9123456780', 'aspirant', 'CDS (IMA / OTA)', 'B.Tech Computer Science', 82, 75),
        commit=True
    )

    # 2. Readiness Tracker
    if cadet_id:
        query_db(
            """
            INSERT INTO readiness_tracker (user_id, physical_1600m, physical_pushups, physical_chinups, written_gk_status, written_math_status, written_eng_status, ssb_stage1_status, notes)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (cadet_id, '5 min 40 sec', 42, 10, 'Strong', 'Moderate', 'Strong', 'Practicing OIR & PPDT', 'Focusing on Indian Ocean maritime security, advanced trigonometry, and interval sprints.'),
            commit=True
        )

    # 3. Recruitment Notices
    notices = [
        (
            'CDS Examination (Combined Defence Services) 2026',
            'Indian Army / Navy / Air Force',
            'CDS (IMA, INA, AFA, OTA)',
            19.0, 25.0,
            'Graduation in Any Stream / B.E. or B.Tech for Navy & Air Force',
            '2026-05-15', '2026-06-15',
            'https://upsc.gov.in',
            'Upcoming',
            'Conducted twice a year by UPSC for admission to Indian Military Academy (Dehradun), Indian Naval Academy (Ezhimala), Air Force Academy (Dundigal), and Officers Training Academy (Chennai). Permanent & Short Service Commission.',
            'Officer Entry'
        ),
        (
            'National Defence Academy & Naval Academy Exam (NDA/NA)',
            'Tri-Services (Army, Navy, Air Force)',
            'NDA (10+2 Cadet Entry)',
            16.5, 19.5,
            '12th Pass (Physics & Maths required for Air Force and Navy Wings)',
            '2026-06-01', '2026-07-02',
            'https://upsc.gov.in',
            'Active',
            'The premier joint services training academy at Khadakwasla, Pune. Trains young cadets for commissioning into the Indian Army, Navy, and Air Force. Includes SSB interview and strict medical tests.',
            'Officer Entry'
        ),
        (
            'AFCAT 02/2026 (Air Force Common Admission Test)',
            'Indian Air Force',
            'AFCAT Flying & Ground Duty',
            20.0, 24.0,
            'Graduation (Minimum 60%) / B.E. / B.Tech (Maths & Physics at 10+2 level)',
            '2026-06-01', '2026-06-30',
            'https://careerindianairforce.cdac.in',
            'Active',
            'Gateway to Flying Branch and Ground Duty (Technical & Non-Technical) branches of the Indian Air Force. Online CBT followed by 5-day Air Force Selection Board (AFSB) interview.',
            'Officer Entry'
        ),
        (
            'Indian Army TGC-142 (Technical Graduate Course)',
            'Indian Army',
            'TGC (Permanent Commission)',
            20.0, 27.0,
            'B.E. / B.Tech passed or in Final Year in recognized engineering streams',
            '2026-07-01', '2026-08-01',
            'https://joinindianarmy.nic.in',
            'Upcoming',
            'Direct SSB entry for engineering graduates. Direct call letter based on degree cut-off marks. No written examination. Commissioning training at Indian Military Academy (IMA), Dehradun.',
            'Technical Entry (No Exam)'
        ),
        (
            'Indian Navy Executive / Technical Branch (SSC B.Tech Entry)',
            'Indian Navy',
            'SSC Officer Entry (Tech/Logistics/ATC)',
            19.5, 25.0,
            'B.E. / B.Tech with min 60% marks in relevant branch',
            '2026-05-20', '2026-06-25',
            'https://joinindiannavy.gov.in',
            'Active',
            'Short Service Commission in Submarine, Naval Architecture, Electrical, Mechanical, and Logistics cadres. Shortlisting based on engineering percentage directly for 5-day Naval SSB interview.',
            'Technical Entry (No Exam)'
        ),
        (
            'Agniveervayu Intake 01/2026 (Air Force Agniveer)',
            'Indian Air Force',
            'Agniveer Vayu (Science & Other than Science)',
            17.5, 21.0,
            '10+2 with Maths, Physics, English (min 50%) or 3-Year Engineering Diploma',
            '2026-04-10', '2026-05-10',
            'https://agnipathvayu.cdac.in',
            'Active',
            'Recruitment under the Agnipath scheme for soldiers in the Indian Air Force. 4-year tenure with Seva Nidhi financial package, life insurance, and 25% permanent absorption opportunity.',
            'Soldier / Airman'
        )
    ]
    for n in notices:
        query_db(
            """
            INSERT INTO recruitment_notices
            (title, force_branch, entry_name, age_min, age_max, qualification, application_start, application_end, official_link, status, description, notification_type)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            n,
            commit=True
        )

    # 4. War Heroes
    heroes = [
        (
            'Major Somnath Sharma',
            'Major',
            'Param Vir Chakra (First Recipient)',
            'Battle of Badgam (Kashmir Operations)',
            'Indian Army',
            '4 Kumaon Regiment',
            1947,
            'The first recipient of India\'s highest military decoration, whose supreme sacrifice saved the Srinagar airfield and the Kashmir valley from falling to invading raiders.',
            'On 3 November 1947, Major Somnath Sharma\'s company at Badgam came under intense attack by 500 Pakistani tribal raiders. Outnumbered 7 to 1, he gallantly moved in the open under heavy mortar and machine-gun fire to coordinate defense and personally loaded ammunition to his gunners. When a mortar shell hit his position, his last words over wireless were: "The enemies are only 50 yards from us. We are heavily outnumbered. We are under devastating fire. I shall not withdraw an inch but will fight to our last man and our last round." His stand delayed the enemy until air support arrived.',
            '/static/img/hero-somnath.svg',
            'I shall not withdraw an inch but will fight to our last man and our last round.'
        ),
        (
            'Captain Vikram Batra',
            'Captain',
            'Param Vir Chakra (Posthumous)',
            'Operation Vijay (Kargil War)',
            'Indian Army',
            '13 JAK RIF (Jammu and Kashmir Rifles)',
            1999,
            'Known by his iconic codename "Shershah", Captain Batra led daredevil assaults on Point 5140 and Point 4875 under murderous artillery fire, immortalizing the phrase "Yeh Dil Mange More!".',
            'During Operation Vijay in June 1999, Captain Vikram Batra led his company in an audacious daylight and night assault on Point 5140, engaging the enemy in hand-to-hand combat and capturing the top. On 7 July 1999, while leading the assault on the steep ledge of Point 4875, he killed 5 enemy soldiers in close combat despite heavy machine-gun fire. When his junior JCO was wounded, Captain Batra stepped into the fire to drag him to safety saying: "You have a family, move back, I will take care of this." Moments later, he was hit in the chest by sniper fire, securing victory for India before falling.',
            '/static/img/hero-batra.svg',
            'Yeh Dil Mange More! Either I will come back after hoisting the Tricolour, or I will come back wrapped in it.'
        ),
        (
            'Subedar Major (Hony. Capt.) Bana Singh',
            'Naib Subedar (later Hony. Capt.)',
            'Param Vir Chakra',
            'Operation Rajiv (Siachen Glacier)',
            'Indian Army',
            '8 JAK LI (Jammu and Kashmir Light Infantry)',
            1987,
            'Conqueror of the highest battlefield in the world, who scaled a 1500-foot sheer ice wall at 21,153 feet in sub-zero blizzard to capture the impregnable Pakistani post, now named Bana Post.',
            'In June 1987, the enemy occupied an invincible post at 21,153 feet on the Siachen glacier, dominating the entire Saltoro ridge. Naib Subedar Bana Singh volunteered to lead a task force of 5 men through a treacherous vertical ice wall at -40°C in an oxygen-depleted zone. Crawling through the blizzard, he lobbed grenades into the enemy bunker and engaged in hand-to-hand bayonet combat, clearing the bunker completely. The post was renamed Bana Post in his honour.',
            '/static/img/hero-bana.svg',
            'In Siachen, the cold tests your flesh, but courage warms your blood for Bharat Mata.'
        ),
        (
            'Major Shaitan Singh',
            'Major',
            'Param Vir Chakra (Posthumous)',
            'Battle of Rezang La (Indo-China War)',
            'Indian Army',
            '13 Kumaon Regiment',
            1962,
            'The immortal stand of Charlie Company at 16,000 ft in Chushul, Ladakh, where 120 Indian soldiers fought to the last man, inflicting over 1,000 casualties on the invading Chinese army.',
            'On 18 November 1962, at 16,000 feet in Rezang La, Ladakh, Major Shaitan Singh commanded Charlie Company, 13 Kumaon. Surrounded by wave after wave of Chinese soldiers with artillery and mortar bombardment, Major Shaitan Singh moved fearlessly from trench to trench under intense fire to motivate his men. Even when grievously wounded by shrapnel, he refused evacuation and ordered his machine gun to be tied to his body so he could keep firing until his last breath.',
            '/static/img/hero-shaitan.svg',
            'How can a man die better than facing fearful odds, for the ashes of his fathers, and the temples of his gods?'
        ),
        (
            'Flying Officer Nirmal Jit Singh Sekhon',
            'Flying Officer',
            'Param Vir Chakra (Posthumous)',
            '1971 Indo-Pak Air War (Srinagar Airfield)',
            'Indian Air Force',
            'No. 18 Squadron "Flying Bullets"',
            1971,
            'The only Indian Air Force officer awarded the Param Vir Chakra, who took off in his tiny Folland Gnat under bombing attack to dogfight six Pakistani Sabre jets alone over Srinagar.',
            'On 14 December 1971, Srinagar airfield was attacked by six PAF F-86 Sabre jets. Flying Officer Nirmal Jit Singh Sekhon immediately scrambled his Folland Gnat aircraft into the sky amid exploding runway craters. Single-handedly engaging six enemy aircraft, he shot down one Sabre and severely damaged another in a furious close-quarters dogfight. Outnumbered six to one and fighting at tree-top level, his aircraft was eventually hit, and he attained martyrdom after saving the Srinagar airstrip from destruction.',
            '/static/img/hero-sekhon.svg',
            'The sky belongs to those who dare to fly through fire.'
        )
    ]
    for h in heroes:
        query_db(
            """
            INSERT INTO heroes
            (name, rank_title, award, battle, service_branch, regiment, year, summary, citation, image_url, quote)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            h,
            commit=True
        )

    # 5. Quiz Categories
    c1_id = query_db(
        """
        INSERT INTO quiz_categories (title, slug, description, duration_minutes, total_questions, force_tag)
        VALUES (%s, %s, %s, %s, %s, %s)
        """,
        ('CDS General Knowledge & Defence Affairs', 'cds-gk', 'Comprehensive multiple choice test based on UPSC CDS syllabus covering Indian Armed Forces, History, Geography, Polity, Science, and Defence Technology.', 15, 10, 'Indian Army / Navy / Air Force'),
        commit=True
    )

    c2_id = query_db(
        """
        INSERT INTO quiz_categories (title, slug, description, duration_minutes, total_questions, force_tag)
        VALUES (%s, %s, %s, %s, %s, %s)
        """,
        ('AFCAT General Awareness & Military Aptitude', 'afcat-ga', 'Exam practice tailored for Indian Air Force AFCAT aspirants, focusing on Air Force history, aircraft systems, military exercises, and spatial reasoning.', 15, 10, 'Indian Air Force'),
        commit=True
    )

    c3_id = query_db(
        """
        INSERT INTO quiz_categories (title, slug, description, duration_minutes, total_questions, force_tag)
        VALUES (%s, %s, %s, %s, %s, %s)
        """,
        ('NDA Mathematics & Physics Quick Drill', 'nda-stem', 'High-yield conceptual problems from 10+2 calculus, vectors, mechanics, and electricity as tested in the UPSC National Defence Academy examination.', 15, 10, 'Tri-Services Cadet'),
        commit=True
    )

    # 6. Questions for Category 1 (CDS)
    cds_questions = [
        (c1_id, 'Who is the Supreme Commander of the Indian Armed Forces according to the Constitution of India?', 'Prime Minister of India', 'President of India', 'Chief of Defence Staff (CDS)', 'Defence Minister of India', 'B', 'Under Article 53(2) of the Constitution of India, the supreme command of the Defence Forces of the Union is vested in the President of India.'),
        (c1_id, 'What is the motto of the Indian Army?', 'Touch the Sky with Glory', 'Service Before Self (सेवा परमो धर्मः)', 'May the Lord of Water be Auspicious unto us', 'Valour and Wisdom', 'B', 'The official motto of the Indian Army is "Service Before Self", written in Sanskrit as "सेवा परमो धर्मः" (Seva Paramo Dharmah).'),
        (c1_id, 'Where is the Indian Naval Academy (INA) located?', 'Pune, Maharashtra', 'Dehradun, Uttarakhand', 'Ezhimala, Kerala', 'Dundigal, Telangana', 'C', 'The Indian Naval Academy is situated at Ezhimala in Kannur district of Kerala. It is the premier officer training academy of the Indian Navy.'),
        (c1_id, 'Which is India\'s first indigenous nuclear-powered ballistic missile submarine (SSBN)?', 'INS Arihant', 'INS Chakra', 'INS Kalvari', 'INS Vikrant', 'A', 'INS Arihant was commissioned in 2016 as India\'s first indigenously designed and built nuclear-powered ballistic missile submarine, completing India\'s nuclear triad.'),
        (c1_id, 'What is the equivalent rank in the Indian Navy to a Major in the Indian Army?', 'Lieutenant Commander', 'Commander', 'Captain', 'Sub-Lieutenant', 'A', 'The rank equivalence is: Army Major = Navy Lieutenant Commander = Air Force Squadron Leader.'),
        (c1_id, 'In which year did Operation Vijay take place in the Kargil sector of Jammu & Kashmir?', '1971', '1984', '1999', '2001', 'C', 'Operation Vijay was the official codename for the Indian military operation to clear Pakistani infiltrators from the heights of Kargil in May-July 1999.'),
        (c1_id, 'Which supersonic cruise missile is jointly developed by India and Russia?', 'Prithvi-II', 'Agni-V', 'BrahMos', 'Astra', 'C', 'BrahMos is named after the Brahmaputra and Moskva rivers, jointly developed by India\'s DRDO and Russia\'s NPO Mashinostroyeniya.'),
        (c1_id, 'Where is the headquarters of the Eastern Naval Command of the Indian Navy situated?', 'Kolkata', 'Visakhapatnam', 'Port Blair', 'Chennai', 'B', 'Eastern Naval Command is headquartered at Visakhapatnam, Andhra Pradesh. Western Naval Command is at Mumbai, and Southern at Kochi.'),
        (c1_id, 'Which tri-service command was established as India\'s first integrated operational command in 2001?', 'Northern Command', 'Strategic Forces Command', 'Andaman and Nicobar Command (ANC)', 'Integrated Defence Staff', 'C', 'The Andaman and Nicobar Command (ANC), based in Port Blair, is India\'s first and only operational unified tri-services theatre command.'),
        (c1_id, 'What is the highest peacetime gallantry award in the Republic of India?', 'Param Vir Chakra', 'Ashoka Chakra', 'Kirti Chakra', 'Vir Chakra', 'B', 'The Ashoka Chakra is the highest peacetime military decoration awarded for valor, courageous action, or self-sacrifice away from the battlefield.')
    ]
    for q in cds_questions:
        query_db(
            """
            INSERT INTO quiz_questions
            (category_id, question_text, option_a, option_b, option_c, option_d, correct_option, explanation)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """,
            q,
            commit=True
        )

    # 7. Questions for Category 2 (AFCAT)
    afcat_questions = [
        (c2_id, 'What is the official motto of the Indian Air Force, derived from Chapter 11, Verse 24 of the Bhagavad Gita?', 'शौर्यं दक्षम युद्ध्ये', 'नभः स्पृशं दीप्तम् (Touch the Sky with Glory)', 'शं नो वरुणः', 'सर्वदा सतर्क', 'B', 'The motto of the IAF is "Nabhaḥ-Spṛśaṁ Dīptam" (Touch the Sky with Glory), taken from the eleventh chapter of the Bhagavad Gita.'),
        (c2_id, 'Which single-engine multirole Light Combat Aircraft (LCA) is indigenously developed by HAL for the IAF?', 'Sukhoi Su-30MKI', 'Dassault Rafale', 'HAL Tejas', 'Mirage 2000', 'C', 'HAL Tejas is a 4.5 generation, single-engine, supersonic, multirole light combat aircraft developed by HAL and ADA.'),
        (c2_id, 'Who was the first and only Marshal of the Indian Air Force (five-star rank)?', 'Subroto Mukerjee', 'Arjan Singh', 'P.C. Lal', 'Nirmal Chandra Suri', 'B', 'In January 2002, Air Chief Marshal Arjan Singh was conferred the rank of Marshal of the Indian Air Force for his distinguished leadership during the 1965 war.'),
        (c2_id, 'Where is the Air Force Academy (AFA) located for commissioning IAF flight cadets?', 'Tambaram, Chennai', 'Dundigal, Hyderabad', 'Yelahanka, Bengaluru', 'Jalahalli, Bengaluru', 'B', 'The Air Force Academy is located in Dundigal, approximately 25 km north-west of Hyderabad in Telangana.'),
        (c2_id, 'Which beyond-visual-range air-to-air missile (BVRAAM) is indigenously developed by DRDO for IAF fighters?', 'Nag', 'Astra', 'Akash', 'Helina', 'B', 'Astra is an all-weather beyond-visual-range air-to-air missile developed by DRDO and integrated with Su-30MKI, LCA Tejas, and MiG-29.'),
        (c2_id, 'In which year was the Indian Air Force officially established under the British Empire?', '1930', '1932', '1947', '1950', 'B', 'The Indian Air Force was officially established on 8 October 1932 as an auxiliary air force of the British Empire; hence 8 October is celebrated as Air Force Day.'),
        (c2_id, 'What is the aerobatic demonstration team of the Indian Air Force that flies Hawk 132 aircraft?', 'Sarang', 'Surya Kiran', 'Gaganyaan', 'Thunderbolts', 'B', 'Surya Kiran Aerobatic Team (SKAT) operates nine BAE Hawk 132 aircraft. The Sarang team is the helicopter display team flying ALH Dhruv.'),
        (c2_id, 'What is the rank in the Indian Air Force equivalent to a Colonel in the Indian Army?', 'Wing Commander', 'Group Captain', 'Air Commodore', 'Squadron Leader', 'B', 'Equivalent ranks: Army Colonel = Air Force Group Captain = Navy Captain.'),
        (c2_id, 'Which operation was launched by the Indian Armed Forces in 1984 to capture the Siachen Glacier in Ladakh?', 'Operation Vijay', 'Operation Meghdoot', 'Operation Safed Sagar', 'Operation Cactus', 'B', 'Operation Meghdoot was launched on 13 April 1984 to establish control over the entire Siachen Glacier ahead of Pakistan.'),
        (c2_id, 'What is the full form of AWACS used in airborne defence surveillance?', 'Airborne Warning and Control System', 'Airborne Weapon and Combat Simulator', 'Autonomous Warfare Aircraft Control Sector', 'Aerospace Warning & Communications System', 'A', 'AWACS stands for Airborne Warning and Control System (e.g. Netra and Phalcon AWACS operated by the Indian Air Force).')
    ]
    for q in afcat_questions:
        query_db(
            """
            INSERT INTO quiz_questions
            (category_id, question_text, option_a, option_b, option_c, option_d, correct_option, explanation)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """,
            q,
            commit=True
        )

    # 8. Questions for Category 3 (NDA STEM)
    nda_questions = [
        (c3_id, 'A projectile is launched from ground level at an angle θ with speed u. At what angle is maximum horizontal range achieved in a vacuum?', '30 degrees', '45 degrees', '60 degrees', '90 degrees', 'B', 'Horizontal range R = (u² sin 2θ) / g. Range is maximum when sin 2θ = 1, which means 2θ = 90°, so θ = 45°.'),
        (c3_id, 'If a matrix A is of order 3x3 and det(A) = 4, then what is the value of det(2A)?', '8', '16', '32', '64', 'C', 'For an n x n matrix, det(k A) = k^n * det(A). Here n=3, k=2, so det(2A) = 2^3 * 4 = 8 * 4 = 32.'),
        (c3_id, 'What is the escape velocity from the surface of the Earth approximately?', '9.8 km/s', '11.2 km/s', '7.9 km/s', '42 km/s', 'B', 'Escape velocity from the surface of Earth is v_e = √(2GM/R) ≈ 11.2 km/s.'),
        (c3_id, 'What is the derivative of f(x) = sin(x) * cos(x) with respect to x?', 'cos(2x)', 'sin(2x)', 'cos²(x)', '-sin²(x)', 'A', 'f(x) = (1/2) sin(2x). The derivative is f\'(x) = (1/2) * 2 * cos(2x) = cos(2x). Alternatively, cos²(x) - sin²(x) = cos(2x).'),
        (c3_id, 'In an electromagnetic wave traveling in free space, what is the phase difference between electric and magnetic field vectors?', '0 radians (in-phase)', 'π/2 radians', 'π radians', '3π/2 radians', 'A', 'In an electromagnetic plane wave in vacuum, the electric field E and magnetic field B oscillate in-phase (phase difference is zero) perpendicular to each other and to the direction of propagation.')
    ]
    for q in nda_questions:
        query_db(
            """
            INSERT INTO quiz_questions
            (category_id, question_text, option_a, option_b, option_c, option_d, correct_option, explanation)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """,
            q,
            commit=True
        )

    # 9. Seed a sample past quiz attempt for Cadet Rahul Sharma
    query_db(
        """
        INSERT INTO quiz_attempts (user_id, category_id, score, total_marks, percentage, time_taken_seconds, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        (cadet_id, c1_id, 8, 10, 80.0, 540, 'Completed'),
        commit=True
    )

    print("[SEED] Seeding completed with default admin, aspirant, notices, heroes, and quizzes.")

if __name__ == '__main__':
    from flask import Flask
    from config import Config
    app = Flask(__name__)
    app.config.from_object(Config)
    with app.app_context():
        seed_all()
