import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
    prs = Presentation()
    # 16:9 widescreen dimensions
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Color Palette
    C_BG_DARK = RGBColor(11, 20, 13)       # Deep Army Dark #0b140d
    C_CARD_BG = RGBColor(21, 42, 28)       # Tactical Card Green #152a1c
    C_CARD_BORDER = RGBColor(46, 89, 58)   # Olive Accent
    C_SAFFRON = RGBColor(255, 153, 51)     # Saffron #ff9933
    C_GOLD = RGBColor(212, 175, 55)        # Army Gold #d4af37
    C_WHITE = RGBColor(255, 255, 255)
    C_MUTED = RGBColor(160, 182, 166)      # Muted Sage
    C_GREEN = RGBColor(46, 204, 113)       # India Green accent
    C_DARK_INNER = RGBColor(8, 15, 10)

    blank_layout = prs.slide_layouts[6]

    def set_slide_bg(slide):
        bg_shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg_shape.fill.solid()
        bg_shape.fill.fore_color.rgb = C_BG_DARK
        bg_shape.line.fill.background()

        # Tricolor header bar
        bar_saffron = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width * 0.333, Inches(0.08))
        bar_saffron.fill.solid()
        bar_saffron.fill.fore_color.rgb = C_SAFFRON
        bar_saffron.line.fill.background()

        bar_white = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, prs.slide_width * 0.333, 0, prs.slide_width * 0.334, Inches(0.08))
        bar_white.fill.solid()
        bar_white.fill.fore_color.rgb = C_WHITE
        bar_white.line.fill.background()

        bar_green = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, prs.slide_width * 0.667, 0, prs.slide_width * 0.333, Inches(0.08))
        bar_green.fill.solid()
        bar_green.fill.fore_color.rgb = C_GREEN
        bar_green.line.fill.background()

    def add_header(slide, tag, title, subtitle=None):
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(11.7), Inches(1.1))
        tf = tx_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p_tag = tf.paragraphs[0]
        p_tag.text = tag.upper()
        p_tag.font.size = Pt(10)
        p_tag.font.bold = True
        p_tag.font.color.rgb = C_SAFFRON

        p_title = tf.add_paragraph()
        p_title.text = title
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = C_WHITE
        p_title.space_before = Pt(3)

        if subtitle:
            p_sub = tf.add_paragraph()
            p_sub.text = subtitle
            p_sub.font.size = Pt(12)
            p_sub.font.color.rgb = C_MUTED
            p_sub.space_before = Pt(2)

    def add_card(slide, left, top, width, height, title, items, badge=None, icon=None, highlight=False):
        # Outer Card
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = C_CARD_BG
        card.line.color.rgb = C_GOLD if highlight else C_CARD_BORDER
        card.line.width = Pt(1.5 if highlight else 1)

        # Content Text Box
        margin = Inches(0.25)
        tb = slide.shapes.add_textbox(left + margin, top + margin, width - (margin * 2), height - (margin * 2))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        # Title
        p0 = tf.paragraphs[0]
        if icon:
            p0.text = f"{icon}  {title}"
        else:
            p0.text = title
        p0.font.size = Pt(14)
        p0.font.bold = True
        p0.font.color.rgb = C_SAFFRON if highlight else C_GOLD

        if badge:
            p_b = tf.add_paragraph()
            p_b.text = f"[{badge}]"
            p_b.font.size = Pt(9)
            p_b.font.color.rgb = C_MUTED
            p_b.space_before = Pt(1)

        # Items
        for item in items:
            p = tf.add_paragraph()
            p.text = f"•  {item}"
            p.font.size = Pt(11)
            p.font.color.rgb = C_WHITE
            p.space_before = Pt(6)

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s1)

    # Decorative Box
    center_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(1.2), Inches(10.33), Inches(5.1))
    center_card.fill.solid()
    center_card.fill.fore_color.rgb = C_CARD_BG
    center_card.line.color.rgb = C_GOLD
    center_card.line.width = Pt(2)

    tb1 = s1.shapes.add_textbox(Inches(2.0), Inches(1.6), Inches(9.33), Inches(4.3))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "🇮🇳  SEVA PARAMO DHARMAH • SERVICE BEFORE SELF  🇮🇳"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = C_SAFFRON
    p.alignment = PP_ALIGN.CENTER

    p = tf1.add_paragraph()
    p.text = "Digital Indian Defence Information System"
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = C_WHITE
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(8)

    p = tf1.add_paragraph()
    p.text = "The Premier Defence Aspirants & Engineering Cadet Portal"
    p.font.size = Pt(18)
    p.font.color.rgb = C_GOLD
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(6)

    p = tf1.add_paragraph()
    p.text = "A Comprehensive Full-Stack Web Platform for UPSC (NDA/CDS), AFCAT, Direct Engineering Entries (TGC/SSC Tech), SSB 5-Day Preparation & Gallantry Hall of Fame"
    p.font.size = Pt(12)
    p.font.color.rgb = C_MUTED
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(16)

    p = tf1.add_paragraph()
    p.text = "Mini Project Presentation  |  Computer Science & Engineering  |  2026"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = C_WHITE
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(28)

    # =========================================================================
    # SLIDE 2: PROJECT OVERVIEW & BACKGROUND
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s2)
    add_header(s2, "Executive Summary", "Project Overview & National Relevance", "Bridging the information and training gap for 1.5M+ annual Indian defence aspirants")

    add_card(s2, Inches(0.8), Inches(1.7), Inches(3.7), Inches(5.1), 
             "Aspirant Demographics", 
             ["Over 15 Lakh youth appear annually across UPSC NDA, CDS, AFCAT, and Agniveer examinations.",
              "Significant lack of awareness regarding direct technical graduate entries (TGC & SSC Tech).",
              "Aspirants struggle with scattered information across different Armed Forces recruitment websites.",
              "Need for a unified digital platform addressing written exams, physical standards, and psychological tests."],
             badge="Market Context", icon="🎯")

    add_card(s2, Inches(4.8), Inches(1.7), Inches(3.7), Inches(5.1), 
             "The Mission & Vision", 
             ["Provide verified, real-time defence recruitment notices from Army, Navy, Air Force & Tri-Services.",
              "Deliver timed Computer-Based Test (CBT) mock exam simulators matching actual UPSC/AFCAT standards.",
              "Equip engineering students with direct SSB entry information requiring no written exam.",
              "Honor Param Vir Chakra heroes to foster officer-like mindset and patriotism."],
             badge="Strategic Vision", icon="🛡️", highlight=True)

    add_card(s2, Inches(8.8), Inches(1.7), Inches(3.7), Inches(5.1), 
             "Core Value Proposition", 
             ["100% Free, centralized digital portal built for national service.",
              "Automated multi-criteria eligibility evaluator across age, degree, and percentage.",
              "Sena Mitra AI assistant for 5-day SSB interview roadmap & 15 OLQ counseling.",
              "Cadet dashboard with physical fitness readiness & written exam tracking."],
             badge="Key Benefits", icon="⭐")

    # =========================================================================
    # SLIDE 3: PROBLEM STATEMENT & SOLUTIONS
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s3)
    add_header(s3, "Problem & Solution Analysis", "Challenges Faced by Aspirants & Our Solutions", "Eliminating traditional barriers through modern web engineering")

    problems = [
        ("Fragmented Official Portals", "joinindianarmy, joinindiannavy, and careerairforce operate independently with separate portals.", "Centralized Notification Console aggregating live notifications, qualifications, and direct links.", "Portal Consolidation"),
        ("Engineering Direct Entry Ignorance", "Thousands of B.Tech students are unaware that TGC/SSC Tech offers direct SSB calls without written exams.", "Engineering-focused direct entry module highlighting cutoff aggregates, training at IMA & OTA.", "B.Tech Advantage"),
        ("Lack of Authentic CBT Simulation", "Most preparation material is printed or static MCQs without realistic exam timer pressure or negative marking.", "Interactive CBT engine with real-time countdown timer, question palette, and negative marking (-0.33).", "Realistic CBT Exam"),
        ("SSB Interview Ambiguity", "SSB has an 80%+ screening rejection rate due to lack of structured guidance on OIR, PPDT, and 15 OLQs.", "Sena Mitra AI provides clear breakdowns of Manso, Vacho, Karmo, Psychological TAT/WAT, and GTO tasks.", "SSB Intelligence")
    ]

    for i, (prob, prob_desc, sol_desc, tag) in enumerate(problems):
        y_pos = Inches(1.7 + (i * 1.25))
        card = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), y_pos, Inches(11.7), Inches(1.1))
        card.fill.solid()
        card.fill.fore_color.rgb = C_CARD_BG
        card.line.color.rgb = C_CARD_BORDER

        tb = s3.shapes.add_textbox(Inches(1.0), y_pos + Inches(0.12), Inches(11.3), Inches(0.85))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = f"Challenge #{i+1}: {prob}"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = C_SAFFRON

        p2 = tf.add_paragraph()
        p2.text = f"Issue: {prob_desc}  ➔  Solution: {sol_desc}"
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = C_WHITE
        p2.space_before = Pt(2)

    # =========================================================================
    # SLIDE 4: SYSTEM ARCHITECTURE & TECH STACK
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s4)
    add_header(s4, "System Design", "Technical Architecture & Implementation Stack", "Modular, scalable, and resilient multi-tier web application architecture")

    layers = [
        ("Presentation Layer", ["Responsive HTML5 & Jinja2 Templates", "Bootstrap 5.3 Framework", "Custom Military Camouflage CSS", "FontAwesome 6 Iconography", "Dynamic CBT JS Runner"], "Frontend UI/UX", "💻"),
        ("Application Layer", ["Python 3.10+ / Flask Framework", "Modular Blueprint Architecture", "Session-based State Management", "Role-Based Access Control (RBAC)", "Custom Template Context Processors"], "Backend Logic", "⚙️"),
        ("Intelligence Engine", ["Sena Mitra Rule-Based AI Engine", "Keyword & Pattern Semantic Matcher", "Knowledge Base covering SSB & OLQs", "RESTful JSON API (/chatbot/api/ask)", "Context-aware Quick Suggestions"], "AI / NLP Layer", "🤖"),
        ("Data & Security Layer", ["Dual-Engine DB (MySQL / SQLite3)", "Auto-fallback Connection Resilience", "Werkzeug PBKDF2 Password Hashing", "Parameterized Query Sanitization", "Database Seeders & Auto-migration"], "Data & Security", "🔒")
    ]

    for i, (title, items, badge, icon) in enumerate(layers):
        x_pos = Inches(0.8 + (i * 2.95))
        add_card(s4, x_pos, Inches(1.7), Inches(2.85), Inches(5.1), title, items, badge=badge, icon=icon, highlight=(i==1 or i==3))

    # =========================================================================
    # SLIDE 5: CORE MODULES & FEATURES
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s5)
    add_header(s5, "Platform Functionalities", "Comprehensive Platform Modules", "Six specialized modules engineered for holistic cadet grooming")

    modules = [
        ("Recruitment Portal", ["Aggregates live openings across Army, Navy, Air Force & Tri-Services.", "Direct application links, age brackets, eligibility criteria, and deadlines.", "Branch-wise filtering (Army / Navy / Air Force / Tri-Services)."], "Module 01", "📢"),
        ("Eligibility Evaluator", ["Dynamic calculation algorithm based on age, gender, degree, and percentage.", "Instantly matches with NDA, CDS, AFCAT, TGC, SSC Tech, Navy, and TA.", "Real-time JSON response with commission type and academy details."], "Module 02", "🧮"),
        ("CBT Mock Test Suite", ["Full simulation of UPSC NDA, CDS, and AFCAT exams with countdown timer.", "Interactive question palette jump, auto-save, and review before submission.", "Automatic evaluation with positive marking (+1) and negative penalty (-0.33)."], "Module 03", "📝"),
        ("Cadet HQ Dashboard", ["Personalized command dashboard displaying overall readiness percentile.", "Physical readiness logging for 1.6 km run, pushups, and chin-ups.", "Historical mock test attempts tracking and review of solutions."], "Module 04", "📊"),
        ("Hall of Fame (PVC)", ["Digital archive honoring 21 Param Vir Chakra recipients.", "Full gazette citations, historical battles, regiment details, and war quotes.", "Rich media cards highlighting heroes like Capt Vikram Batra & Maj Somnath Sharma."], "Module 05", "🎖️"),
        ("Physical Fitness Guide", ["Benchmark criteria for Indian Army physical standards.", "Training drill routines for 1.6 km run (Group 1: <= 5m30s, Group 2: <= 5m45s).", "Medical standards: visual acuity, height/weight charts, chest expansion."], "Module 06", "🏃")
    ]

    for i, (m_title, m_items, m_badge, m_icon) in enumerate(modules):
        col = i % 3
        row = i // 3
        x_pos = Inches(0.8 + (col * 3.95))
        y_pos = Inches(1.7 + (row * 2.6))
        add_card(s5, x_pos, y_pos, Inches(3.8), Inches(2.45), m_title, m_items, badge=m_badge, icon=m_icon)

    # =========================================================================
    # SLIDE 6: CBT MOCK TEST ENGINE & ANALYTICS
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s6)
    add_header(s6, "Testing & Evaluation Engine", "Computer-Based Test (CBT) Simulator & Analytics", "Empowering cadets with instant feedback and deep question analysis")

    add_card(s6, Inches(0.8), Inches(1.7), Inches(5.7), Inches(5.1),
             "Real-Time CBT Exam Console",
             ["Live countdown timer (MM:SS) with visual alert (< 2 min warning).",
              "Interactive Question Palette showing Answered (Green), Current (Saffron), and Unanswered (Dark).",
              "Single-question focus with Previous / Next navigation and modal submission confirmation.",
              "Automatic submission on timer expiry to replicate strict UPSC exam conditions.",
              "Client-side event listeners tracking elapsed time and option changes seamlessly."],
             badge="Exam Simulation", icon="⏱️", highlight=True)

    add_card(s6, Inches(6.8), Inches(1.7), Inches(5.7), Inches(5.1),
             "Detailed Performance & Solutions Analysis",
             ["Scorecard displaying total marks, score, percentage, and time taken.",
              "Performance qualification badge (SSB Qualified / Average / Needs Work).",
              "Comprehensive question-by-question review showing selected option vs correct option.",
              "Color-coded answer status: Correct (+1.0), Incorrect (-0.33 penalty), or Unattempted.",
              "Detailed tactical solution explanations provided for every single question in the bank."],
             badge="Deep Analytics", icon="📈")

    # =========================================================================
    # SLIDE 7: SENA MITRA AI ENGINE
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s7)
    add_header(s7, "Artificial Intelligence Assistant", "Sena Mitra — AI Defence Preparation Guide", "24/7 intelligent mentorship for SSB stages, psychological tests, and syllabus queries")

    add_card(s7, Inches(0.8), Inches(1.7), Inches(3.7), Inches(5.1),
             "5-Day SSB Interview Engine",
             ["Day 1: Screening Test (OIR Verbal/Non-Verbal + PPDT narration & discussion).",
              "Day 2: Psychological Battery (TAT 12 pictures, WAT 60 words, SRT 60 situations, SDT self-description).",
              "Day 3 & 4: GTO Ground Tasks (PGT, HGT, Snake Race, Command Task, Final Group Task).",
              "Day 5: Final Board Conference & Recommendation announcement."],
             badge="SSB Blueprint", icon="🎯")

    add_card(s7, Inches(4.8), Inches(1.7), Inches(3.7), Inches(5.1),
             "15 Officer Like Qualities (OLQs)",
             ["Factor 1 (Planning & Organizing): Effective Intelligence, Reasoning Ability, Organizing Ability, Power of Expression.",
              "Factor 2 (Social Adjustment): Social Adaptability, Cooperation, Sense of Responsibility.",
              "Factor 3 (Social Effectiveness): Initiative, Self Confidence, Speed of Decision, Influencing Ability, Liveliness.",
              "Factor 4 (Dynamic): Determination, Courage, Stamina."],
             badge="Core Psychological Assessment", icon="🧠", highlight=True)

    add_card(s7, Inches(8.8), Inches(1.7), Inches(3.7), Inches(5.1),
             "Engineering Entry Advisory",
             ["TGC (Technical Graduate Course) for B.Tech final year / graduates for permanent commission.",
              "SSC (Tech) for men and women engineering graduates for short service commission.",
              "Cutoff aggregate criteria, branches permitted (CSE, ECE, Mech, Civil, IT, Electrical).",
              "Direct SSB call letter mechanism without any written examination."],
             badge="Career Pathways", icon="💡")

    # =========================================================================
    # SLIDE 8: CADET DASHBOARD & FITNESS READINESS
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s8)
    add_header(s8, "Aspirant Command Console", "Cadet HQ Dashboard & Readiness Tracker", "Continuous self-assessment of physical stamina, written syllabus, and mock scores")

    add_card(s8, Inches(0.8), Inches(1.7), Inches(3.7), Inches(5.1),
             "Cadet Profile & Metrics",
             ["Displays Aspirant's Target Entry (CDS, NDA, AFCAT, TGC, etc.) and Education.",
              "Live aggregate metrics: Total Tests Attempted, Average Score, Best Score, and Active Openings.",
              "Overall Physical Fitness Score (out of 100) and Written Exam Readiness percentage.",
              "Quick Profile Updater modal for contact, target wing, and educational qualifications."],
             badge="Profile Management", icon="👤")

    add_card(s8, Inches(4.8), Inches(1.7), Inches(3.7), Inches(5.1),
             "Physical Fitness Logging",
             ["1.6 km Run Timing selector with military group thresholds (<= 5:30, <= 5:45, <= 6:15).",
              "Push-ups repetition recorder with weighted point attribution.",
              "Chin-ups (Heam) repetitions tracker measuring upper body pulling strength.",
              "Dynamic calculation updating the cadet's physical score in the core database."],
             badge="Physical Conditioning", icon="🏃", highlight=True)

    add_card(s8, Inches(8.8), Inches(1.7), Inches(3.7), Inches(5.1),
             "Syllabus & Attempt History",
             ["Status tracking for General Knowledge / Current Affairs, Mathematics, and English.",
              "SSB Stage 1 readiness selector (Confident / Practicing / Not Started).",
              "Cadet personal training notes & logbook for daily drill reflections.",
              "Complete historical table of CBT attempts with 1-click solution review access."],
             badge="Academic Progress", icon="📚")

    # =========================================================================
    # SLIDE 8B: MILITARY TRAINING, BATTALION POSTINGS & BASE OPERATIONS
    # =========================================================================
    s8b = prs.slides.add_slide(blank_layout)
    set_slide_bg(s8b)
    add_header(s8b, "Operational Life & Regimens", "Military Training, Battalion Postings & Base Operations", "Inside the cradle of leadership, operational deployments, and cantonment life")

    add_card(s8b, Inches(0.8), Inches(1.7), Inches(3.7), Inches(5.1),
             "Training Academies & Schools",
             ["Pre-Commission: NDA (Khadakwasla 3-yr Joint Services), IMA (Dehradun Chetwode Motto), OTA (Chennai SSC), INA (Ezhimala), AFA (Dundigal).",
              "HAWS (Gulmarg): Extreme sub-zero alpine survival, glacier climbing, and combat skiing for Siachen deployment.",
              "CIJWS (Vairengte, Mizoram): 'Fight the Guerrilla like a Guerrilla' jungle warfare.",
              "CTW (Belgaum): 35-day Ghatak Commando Course, 40km speed marches.",
              "PTS (Agra): 5 parachute jumps earning the Maroon Beret for Para SF."],
             badge="Training Regimens", icon="🎓")

    add_card(s8b, Inches(4.8), Inches(1.7), Inches(3.7), Inches(5.1),
             "Battalion Postings & Fronts",
             ["Northern Command (HQ Udhampur): Siachen Glacier (18,000–22,000 ft at -50°C), LoC Pickets (Uri, Poonch, Rajouri), Eastern Ladakh LAC (Galwan, DBO, Pangong).",
              "Eastern Command (HQ Kolkata): Tawang (Bum La pass 15,200 ft), Sikkim (Nathu La & Doklam), and North-East counter-insurgency.",
              "Desert & Western: Thar Desert strike corps (Jaisalmer, Bikaner, Barmer), Sir Creek waterborne commando patrols.",
              "2-to-3-year rotational cycles between field/high-altitude posts and peace cantonments."],
             badge="Operational Deployments", icon="🗺️", highlight=True)

    add_card(s8b, Inches(8.8), Inches(1.7), Inches(3.7), Inches(5.1),
             "Base Operations & Daily Life",
             ["Clockwork Routine: 05:30 Reveille Bugle, 06:15 PT/Obstacle Course, 08:30 Guard Mount, 09:15 Weapon Kote maintenance, 16:30 Unit sports, 18:30 Retreat Bugle, 22:00 Taps.",
              "Quarter Guard: Sanctum sanctorum guarding Unit Colours and Regimental Silver 24/7.",
              "Unit Kote: High-security vault with strict double-key weapon accounting.",
              "Active Ops: Quick Reaction Teams (QRT) ready in 90s, Operation Sadbhavana civic action, and joint bilateral war games (Yudh Abhyas, Desert Cyclone)."],
             badge="Cantonment Routine", icon="🪖")

    # =========================================================================
    # SLIDE 9: HEADQUARTERS COMMAND CONSOLE (ADMIN)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s9)
    add_header(s9, "Administrative Capabilities", "Headquarters Command Console (Admin CRUD)", "Role-based control center for recruitment updates, user accounts, and test questions")

    admin_features = [
        ("Cadet Roster Management", ["View complete registered cadet database with target entries and fitness scores.", "One-click role toggle between Aspirant and Headquarters Administrator.", "Safe deletion controls preventing accidental self-lockout."], "User Control", "👥"),
        ("Recruitment Notices Publisher", ["Full CRUD operations: Create, Edit, and Delete official recruitment notices.", "Set title, branch, age brackets, qualification, deadlines, and official links.", "Status flags: Active, Upcoming, and Closed notifications."], "Content Management", "📢"),
        ("Param Vir Chakra Hall of Fame", ["Manage PVC citations, regiment history, battle records, and iconic quotes.", "Edit hero details, image assets, and gazette citations.", "Showcases bravery to inspire thousands of portal visitors daily."], "Gallantry Archive", "🎖️"),
        ("Mock Question Bank Console", ["Category-filtered question management (NDA, CDS, AFCAT, SSB OIR).", "Add multi-choice questions with 4 options, correct answer, and explanation.", "Delete outdated questions to ensure the bank remains fresh and relevant."], "Exam Administration", "❓")
    ]

    for i, (title, items, badge, icon) in enumerate(admin_features):
        col = i % 2
        row = i // 2
        x_pos = Inches(0.8 + (col * 5.95))
        y_pos = Inches(1.7 + (row * 2.6))
        add_card(s9, x_pos, y_pos, Inches(5.8), Inches(2.45), title, items, badge=badge, icon=icon, highlight=(i==1 or i==3))

    # =========================================================================
    # SLIDE 10: DATABASE ARCHITECTURE & ENTITIES
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s10)
    add_header(s10, "Data Model", "Database Schema & Entity Relationships", "Relational schema designed for transactional integrity and dual-engine compatibility")

    entities = [
        ("users", ["id (PK, AUTO_INCREMENT)", "name, email, password_hash", "phone, role ('aspirant'/'admin')", "target_entry, education", "physical_score, written_prep_percent"], "Core Account Entity"),
        ("recruitment_notices", ["id (PK, AUTO_INCREMENT)", "title, force_branch, entry_name", "age_min, age_max, qualification", "application_start, application_end", "official_link, status, notification_type"], "Notification Records"),
        ("heroes", ["id (PK, AUTO_INCREMENT)", "name, rank_title, award", "battle, service_branch, regiment", "year, summary, citation", "image_url, quote"], "Gallantry Archive"),
        ("quiz_categories", ["id (PK, AUTO_INCREMENT)", "title, force_tag, description", "duration_minutes, total_marks", "Has 1-to-Many relation with questions"], "Mock Test Definitions"),
        ("quiz_questions", ["id (PK, AUTO_INCREMENT)", "category_id (FK -> quiz_categories)", "question_text, option_a/b/c/d", "correct_option ('A'/'B'/'C'/'D')", "explanation"], "MCQ Question Bank"),
        ("quiz_attempts & responses", ["attempts: user_id, category_id, score, percentage, time_taken_seconds", "responses: attempt_id, question_id, selected_option, is_correct", "Stores granular historical answers"], "CBT Result Records")
    ]

    for i, (tbl, cols, desc) in enumerate(entities):
        col = i % 3
        row = i // 3
        x_pos = Inches(0.8 + (col * 3.95))
        y_pos = Inches(1.7 + (row * 2.6))
        add_card(s10, x_pos, y_pos, Inches(3.8), Inches(2.45), f"Table: {tbl}", cols, badge=desc, icon="🗄️")

    # =========================================================================
    # SLIDE 11: TESTING, SECURITY & RESILIENCE
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s11)
    add_header(s11, "Quality Assurance", "Testing Verification & Security Architecture", "Rigorous end-to-end testing with enterprise defensive coding practices")

    add_card(s11, Inches(0.8), Inches(1.7), Inches(5.7), Inches(5.1),
             "Comprehensive Automated Testing Suite",
             ["100% Pass Rate across all public, protected, and administrative routes.",
              "Verified HTTP Status 200 OK on: Home, Armed Forces, Recruitment, Eligibility, Heroes, Fitness, About, CBT Mock tests, Login, Register, Cadet Dashboard, and Admin panels.",
              "Cadet registration & PBKDF2 authentication flow tested and verified.",
              "Mock CBT submission test completed with score and percentage validation.",
              "Sena Mitra AI JSON API verified with structured responses and suggestion tags.",
              "Eligibility Calculator verified matching 7 distinct defence commissions."],
             badge="100% Test Coverage", icon="✅", highlight=True)

    add_card(s11, Inches(6.8), Inches(1.7), Inches(5.7), Inches(5.1),
             "Security & Operational Resilience",
             ["Password Hashing: Werkzeug PBKDF2 SHA-256 prevents credential leaks.",
              "Role-Based Access Control: @admin_required and @login_required decorators.",
              "SQL Injection Defense: Parameterized SQL tuples with query_db abstraction.",
              "Cross-Browser Compatibility: Verified across Chrome, Safari, Firefox & Edge.",
              "Dual Database Failover: Automatic fallback from MySQL to SQLite3 ensures zero downtime if MySQL service is unavailable."],
             badge="Defensive Engineering", icon="🛡️")

    # =========================================================================
    # SLIDE 12: FUTURE SCOPE & CONCLUSION
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s12)
    add_header(s12, "Roadmap & Vision", "Future Enhancements & Conclusion", "Building the next-generation digital training ground for Bharat's future commanders")

    add_card(s12, Inches(0.8), Inches(1.7), Inches(5.7), Inches(5.1),
             "Future Development Roadmap",
             ["AI-Powered PPDT & TAT Story Evaluation: Computer Vision & LLM-driven thematic apperception feedback.",
              "Physical GPS Mobile App Companion: GPS-assisted 1.6 km run cadence and route tracking with biometric integration.",
              "Regional Language Localization: Supporting Hindi, Punjabi, Marathi, Tamil, and Telugu for pan-India cadets.",
              "DigiLocker Integration: Seamless document verification and automated NCC C-Certificate grading check.",
              "Live Peer Discussion Forum: Supervised cadet mock GD/Lecturette video practice rooms."],
             badge="Strategic Roadmap", icon="🚀")

    # Conclusion Card on the right
    card_end = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.7), Inches(5.7), Inches(5.1))
    card_end.fill.solid()
    card_end.fill.fore_color.rgb = C_CARD_BG
    card_end.line.color.rgb = C_GOLD
    card_end.line.width = Pt(2)

    tb_end = s12.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.1), Inches(4.5))
    tf_end = tb_end.text_frame
    tf_end.word_wrap = True

    p = tf_end.paragraphs[0]
    p.text = "🇮🇳  MISSION SUMMARY"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = C_SAFFRON

    points = [
        "Digital Indian Defence Information System fulfills a critical national need by democratizing high-quality defence preparation for aspirants from every corner of India.",
        "Combines engineering precision (Flask, Python, SQL) with patriotic inspiration (PVC Hall of Fame).",
        "Demonstrates complete full-stack mastery: responsive UI, dynamic CBT testing engines, rule-based AI counseling, and robust administrative governance.",
        "Dedicated to the valour, courage, and selfless sacrifice of the Indian Armed Forces."
    ]

    for pt in points:
        p = tf_end.add_paragraph()
        p.text = f"•  {pt}"
        p.font.size = Pt(11)
        p.font.color.rgb = C_WHITE
        p.space_before = Pt(8)

    p_last = tf_end.add_paragraph()
    p_last.text = "Thank You! Jai Hind! 🇮🇳\nOpen for Questions & Discussion"
    p_last.font.size = Pt(14)
    p_last.font.bold = True
    p_last.font.color.rgb = C_GOLD
    p_last.alignment = PP_ALIGN.CENTER
    p_last.space_before = Pt(16)

    # Output file
    output_path = "/Users/rohitkumar/Desktop/jai hind ki sena/Jai_Hind_Ki_Sena_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation generated successfully at: {output_path}")

if __name__ == '__main__':
    build_presentation()
