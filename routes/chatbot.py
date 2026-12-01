from flask import Blueprint, render_template, request, jsonify
import re

chatbot_bp = Blueprint('chatbot', __name__)

# Knowledge Engine responses
DEFENCE_KNOWLEDGE = [
    {
        'keywords': ['ssb', 'selection board', '5 day', 'stage 1', 'stage 2', 'interview procedure', 'ppdt', 'oir'],
        'title': 'SSB 5-Day Selection Board Procedure',
        'response': """
**Services Selection Board (SSB) 5-Day Overview:**

1. **Day 1: Stage-I Screening**
   - **OIR Test:** Officer Intelligence Rating (Verbal & Non-Verbal reasoning test).
   - **PPDT:** Picture Perception & Description Test (30 sec view, 1 min write character details, 3 min story, group discussion).
   - *Result announced on Day 1 afternoon; screened-in candidates stay for Stage-II.*

2. **Day 2: Psychological Testing (Manso)**
   - **TAT (Thematic Apperception Test):** 11 pictures + 1 blank slide (4 min per story).
   - **WAT (Word Association Test):** 60 words, 15 seconds per word.
   - **SRT (Situation Reaction Test):** 60 practical situations in 30 minutes.
   - **SDT (Self Description Test):** Parents, teachers, friends, self-opinion, and traits to develop.

3. **Day 3 & 4: Group Testing Officer (GTO) Tasks (Karmo)**
   - Group Discussion (GD) & Group Planning Exercise (GPE).
   - Progressive Group Task (PGT) & Half Group Task (HGT).
   - Snake Race (Group Obstacle Race), Lecturette, Individual Obstacles (10 tasks), and Command Task.
   - Final Group Task (FGT).

4. **Day 2/3/4: Personal Interview (Vacho)**
   - One-on-one conversation with the Interviewing Officer (IO) covering PIQ form, academics, general awareness, hobbies, and defence motivation.

5. **Day 5: Board Conference & Final Recommendation**
   - All board assessors convene, discuss candidate assessment, declare results, and recommended candidates undergo Medical Examination.
        """
    },
    {
        'keywords': ['olq', 'officer like qualities', '15 olq', 'qualities'],
        'title': '15 Officer Like Qualities (OLQs)',
        'response': """
**The 15 Officer Like Qualities (OLQs) assessed at SSB:**

**Factor I: Planning and Organizing (Mind)**
1. Effective Intelligence
2. Reasoning Ability
3. Organizing Ability
4. Power of Expression

**Factor II: Social Adjustment (Heart)**
5. Social Adaptability
6. Cooperation
7. Sense of Responsibility

**Factor III: Social Effectiveness (Leadership)**
8. Initiative
9. Self Confidence
10. Speed of Decision
11. Ability to Influence the Group
12. Liveliness

**Factor IV: Dynamic (Guts & Determination)**
13. Determination
14. Courage
15. Stamina (Mental & Physical endurance)

*Tip: SSB does not test rote knowledge; it evaluates whether these qualities are genuinely part of your natural personality!*
        """
    },
    {
        'keywords': ['physical', 'fitness', 'running', '1.6 km', 'push ups', 'chin ups', 'pull ups', 'run time'],
        'title': 'Physical Fitness Standards & Tips',
        'response': """
**Standard Military Fitness Benchmarks:**

1. **1.6 km (1 Mile) Run:**
   - *Excellent:* Under 5 minutes 30 seconds (60 marks in rally).
   - *Good:* 5 minutes 31 seconds to 5 minutes 45 seconds (48 marks).
   - *SSB Cadet baseline:* Ability to complete 2.4 km in 10 minutes comfortably.

2. **Calisthenics Requirements:**
   - **Push-ups:** 35 to 45 non-stop with strict form.
   - **Chin-ups (Beam):** 10 continuous strict overhand/underhand pull-ups (40 marks in rally).
   - **Sit-ups:** 30+ repetitions.
   - **Ditch Jump:** 9-foot ditch clearance without hesitation.
   - **Zig-Zag Balance:** Steady agility walk across narrow balance beams.

*Training Strategy:* Train with progressive overload: 3 days of interval sprints (400m x 4), 2 days of endurance tempo runs (5 km), and daily core/pull strength.
        """
    },
    {
        'keywords': ['medical', 'height', 'weight', 'eyesight', 'lasik', 'vision', 'tattoo', 'specs'],
        'title': 'Medical & Physical Standards',
        'response': """
**Key Defence Medical Requirements:**

1. **Height Standards:**
   - *Army Male:* Minimum 157.5 cm (152 cm for Gorkhas/Northeast/Garhwalis).
   - *Navy Male:* Minimum 157 cm.
   - *Air Force (Flying):* Minimum 162.5 cm (leg length 99 to 120 cm).
   - *Female Aspirants:* Minimum 152 cm.

2. **Eyesight Standards:**
   - *Army (Infantry/Armoured):* Uncorrected 6/36, Corrected with glasses 6/6 (Myopia not beyond -2.5D, Hypermetropia +2.5D).
   - *Air Force (Flying Branch):* Strict 6/6 in each eye without glasses (LASIK permitted only above 20 years with specific corneal thickness and stabilization criteria).
   - *Color Blindness:* Normal color vision (CP-II/CP-III depending on branch).

3. **Tattoo Policy:**
   - Permanent body tattoos are permitted **only on inner face of forearms** and reverse of palm. Tattoos on any other body part or offensive designs are strictly disqualified.
        """
    },
    {
        'keywords': ['tgc', 'ssc tech', 'engineer', 'engineering', 'btech', 'no exam', 'direct ssb'],
        'title': 'Direct Entry for Engineering Students (No Written Exam!)',
        'response': """
**Exclusive Pathways for Engineering Students (B.E. / B.Tech):**

1. **Indian Army TGC (Technical Graduate Course):**
   - Permanent Commission for male engineers (age 20-27).
   - **No written exam!** Direct SSB call letters issued based on engineering semester aggregate cutoff.
   - Training at Indian Military Academy (IMA), Dehradun.

2. **Indian Army SSC (Tech) Men & Women:**
   - Short Service Commission for male and female engineering graduates.
   - Direct SSB entry; training at Officers Training Academy (OTA), Chennai.

3. **Indian Navy Executive & Technical (SSC):**
   - Direct entry based on normalized B.Tech degree marks.
   - Branches: Submarine cadre, Marine, Electrical, Naval Architecture, and IT cadres.

4. **AFCAT (EKT - Engineering Knowledge Test):**
   - Air Force Aeronautical Engineering (Electronics & Mechanical) branches.

*As an engineering cadet, your analytical problem solving and technical mastery give you an unmatched edge in defence modernization and direct SSB entries!*
        """
    },
    {
        'keywords': ['nda', 'national defence academy', '12th', 'age nda', 'after 12th'],
        'title': 'NDA (National Defence Academy) Entry Guide',
        'response': """
**National Defence Academy (NDA) Essentials:**

- **Eligibility:** 10+2 passing or appearing, age 16.5 to 19.5 years.
- **Wings:** Army (any stream), Navy & Air Force (Physics + Maths mandatory).
- **Exam Pattern:**
  - *Paper 1:* Mathematics (300 marks, 120 questions, 2.5 hours).
  - *Paper 2:* General Ability Test (GAT) - English (200 marks) + GK/Science/History (400 marks).
  - Total Written = 900 marks; SSB Interview = 900 marks.
- **Location:** Khadakwasla, Pune. The world's first tri-service military academy!
- **Cadet Life:** 3 years for JNU BA/BSc/BTech degree followed by 1 year specialized commissioning academy.
        """
    },
    {
        'keywords': ['cds', 'combined defence services', 'ima', 'ota', 'afa', 'ina'],
        'title': 'CDS (Combined Defence Services) Exam Guide',
        'response': """
**CDS (UPSC) Overview:**

- **Academies:**
  - **IMA (Indian Military Academy, Dehradun):** English + GK + Elementary Maths.
  - **INA (Indian Naval Academy, Ezhimala):** English + GK + Elementary Maths (Engineering degree).
  - **AFA (Air Force Academy, Dundigal):** English + GK + Elementary Maths (Degree with 10+2 Physics & Maths).
  - **OTA (Officers Training Academy, Chennai):** English + GK only (**No Maths paper!** Men & Women).
- **Exam Frequency:** Twice a year (CDS-I in April/May, CDS-II in September).
- **Marking Scheme:** Negative marking of 0.33 for every incorrect MCQ.
        """
    },
    {
        'keywords': ['hero', 'batra', 'sharma', 'pvc', 'param vir chakra', 'bana singh', 'shaitan singh', 'sekhon', 'gallantry'],
        'title': 'Param Vir Chakra Heroes & Inspiration',
        'response': """
**Inspiration from Param Vir Chakra Legends:**

- **Major Somnath Sharma (1947):** First recipient of the PVC. Badgam battle. "I shall not withdraw an inch but will fight to our last man and our last round."
- **Captain Vikram Batra (1999):** The Lion of Kargil. Point 5140 and Point 4875. "Yeh Dil Mange More!"
- **Subedar Major Bana Singh (1987):** Conquered the Siachen Glacier at 21,153 ft at -40°C.
- **Major Shaitan Singh (1962):** Rezang La stand where 120 brave hearts held against thousands of enemy troops.
- **Flying Officer Nirmal Jit Singh Sekhon (1971):** Only IAF Param Vir Chakra awardee who took on 6 enemy Sabre jets solo.

*Emulate their selfless devotion, unflinching courage, and discipline in your daily cadet journey!*
        """
    },
    {
        'keywords': ['training', 'academy', 'academies', 'nda training', 'ima training', 'ota', 'cadet life', 'haws', 'cijws', 'belgaum', 'warfare school'],
        'title': 'Military Training & Elite Warfare Schools',
        'response': """
**Military Training Regimens in the Indian Armed Forces:**

1. **Pre-Commissioning Academies:**
   - **NDA (Khadakwasla):** 3-Year joint training for Army, Navy, Air Force cadets. 18 Squadrons, cross-country runs, drill, and JNU degree followed by 1 year specialized academy.
   - **IMA (Dehradun):** The cradle of Army officers. Chetwode Motto, tactical battle drills, mountain marches, culminating in the historic 'Antim Pag' (Final Step).
   - **OTA (Chennai):** 49-week intensive course for Short Service Commission (Men & Women) and technical graduates.
   - **INA (Ezhimala) & AFA (Dundigal):** Specialized seamanship/navigation and military flight training on PC-7 Mk II trainers.

2. **Specialized Battle Warfare Schools:**
   - **HAWS (Gulmarg):** High-altitude survival, combat skiing, and glacier warfare for Siachen troops.
   - **CIJWS (Vairengte, Mizoram):** World's finest jungle counter-insurgency school ("Fight the Guerrilla like a Guerrilla").
   - **CTW (Belgaum):** Notorious 35-day Ghatak Commando Course with 40 km speed marches carrying 20 kg battle gear.
   - **PTS (Agra):** 5 parachute jumps from AN-32 aircraft to earn the Maroon Beret for Para & Para SF.
        """
    },
    {
        'keywords': ['posting', 'posted', 'batallion', 'battalion', 'borders', 'siachen', 'loc', 'lac', 'galwan', 'tawang', 'commands', 'deploy'],
        'title': 'Where Battalions are Posted & Operational Commands',
        'response': """
**Operational Commands & Frontline Battalion Deployments:**

Indian Army battalions follow a 2-to-3-year rotation between **Field/High-Altitude Postings** and **Peace Cantonments**:

1. **Northern Command (HQ Udhampur) - Most Active:**
   - **Siachen Glacier:** 18,000–22,000 ft (Saltoro Ridge, Bana Post). Sub-zero (-50°C) blizzards and extreme high-altitude survival.
   - **Line of Control (LoC):** Kupwara, Uri, Poonch, Rajouri, Dras, Kargil. 24/7 counter-infiltration and sniper watch in fortified bunkers.
   - **Eastern Ladakh (LAC):** Galwan Valley, Pangong Tso, Daulat Beg Oldie (DBO). Mechanized T-90 tank and BMP patrols at 14,000 ft.

2. **Eastern Command (HQ Kolkata):**
   - **Arunachal Pradesh (LAC):** Tawang (Bum La pass at 15,200 ft, Yangtse), Walong, and Kibithu.
   - **Sikkim (LAC):** Nathu La and Doklam plateau surveillance.
   - **North East CI:** Counter-insurgency with the Assam Rifles.

3. **Western & South Western Commands (HQ Chandimandir & Jaipur):**
   - **Thar Desert:** Jaisalmer, Bikaner, Barmer, Pokhran ranges. 50°C extreme heat mechanized armored operations.
   - **Sir Creek & Rann of Kutch:** Waterborne amphibious commando patrols.

4. **Tri-Services & Strategic Commands:**
   - **Andaman & Nicobar Command (Port Blair):** Guarding the vital Malacca Strait maritime trade choke point.
        """
    },
    {
        'keywords': ['base', 'cantonment', 'quarter guard', 'kote', 'reveille', 'retreat', 'mess', 'qrt', 'barakhana', 'daily routine', 'going on', 'base life'],
        'title': 'What Happens on a Military Base & Cantonment Life',
        'response': """
**Daily Life & Operations Inside a Military Base:**

1. **Clockwork Daily Routine & Bugle Calls:**
   - **05:30 Reveille Bugle:** Base awakens; turnout check and PT kit muster.
   - **06:15 Physical Training (PT):** 5 km run, Battle Physical Efficiency Test (BPET), obstacle courses.
   - **08:30 Morning Fall-In & Guard Mount:** Subedar Major inspects state of the battalion.
   - **09:15 Weapon Maintenance (Kote):** Stripping, cleaning, and zeroing of SIG 716, AK-203, and sniper rifles.
   - **10:30 Tactical Lessons:** Map reading, sand model battle drills, drone surveillance.
   - **16:30 Unit Sports:** Mandatory football, boxing, cross-country inter-company competitions.
   - **18:30 Retreat Bugle:** Lowering of the National Tricolour with formal armed guard honors.
   - **22:00 Taps (Lights Out):** Perimeter sentries take over; Quick Reaction Teams (QRT) stand by.

2. **Key Base Establishments:**
   - **Quarter Guard:** Sanctum sanctorum housing the Unit Colours and Regimental Silver, guarded 24/7.
   - **The Kote (Armory):** High-security vault housing all weapons under double-lock security.
   - **Officers' Mess & JCOs' Club:** Living heritage with formal dining-in traditions, silver trophies, and pipers.

3. **Active Base Operations:**
   - **QRT (Quick Reaction Team):** Heavily armed assault team ready 24/7 to counter perimeter threats in under 90 seconds.
   - **Operation Sadbhavana:** Civic education, healthcare, and infrastructure projects for nearby border villages.
   - **Bilateral Military Exercises:** Drills like Ex Yudh Abhyas, Ex Desert Cyclone, and Ex Mitra Shakti.
        """
    }
]

@chatbot_bp.route('/')
def chat_view():
    return render_template('chatbot.html')

@chatbot_bp.route('/api/ask', methods=['POST'])
def ask_chatbot():
    data = request.get_json() or {}
    query = data.get('message', '').strip().lower()

    if not query:
        return jsonify({
            'reply': "Jai Hind! I am **Sena Mitra**, your defence preparation assistant. Ask me anything about SSB interview stages, NDA/CDS/AFCAT eligibility, physical fitness routines, or Indian Armed Forces history!"
        })

    # Match best knowledge entry
    best_match = None
    max_score = 0

    for item in DEFENCE_KNOWLEDGE:
        score = sum(1 for kw in item['keywords'] if kw in query)
        if score > max_score:
            max_score = score
            best_match = item

    if best_match and max_score > 0:
        return jsonify({
            'reply': best_match['response'],
            'title': best_match['title'],
            'suggestions': [
                "What are the 15 Officer Like Qualities (OLQs)?",
                "Explain the 5-day SSB interview procedure",
                "Direct SSB entries for Engineering students (TGC)",
                "Physical fitness standards for 1.6 km run"
            ]
        })

    # Dynamic contextual response if no direct match
    default_reply = (
        f"**Jai Hind, Cadet!** Regarding *\"{query}\"*:\n\n"
        "Here are key recommendations from the Army Selection Headquarters:\n"
        "1. **Discipline & Consistency:** Maintain daily morning physical conditioning (1.6 km running, pull-ups, push-ups).\n"
        "2. **General & Strategic Awareness:** Read current affairs regarding India's borders, multilateral defence pacts (QUAD, BRICS), and recent indigenous platforms like INS Vikrant, Tejas Mk1A, and S-400.\n"
        "3. **SSB Preparation:** Cultivate Officer Like Qualities (OLQs) such as teamwork, initiative, and clear expression in your daily student life.\n\n"
        "Try asking me about:\n"
        "- *'SSB 5-day interview procedure'*\n"
        "- *'15 Officer Like Qualities (OLQs)'*\n"
        "- *'Direct entries for engineering students'*\n"
        "- *'Physical fitness run time standards'*."
    )

    return jsonify({
        'reply': default_reply,
        'suggestions': [
            "What is the SSB 5-day selection procedure?",
            "What are the 15 OLQs assessed by psychologists?",
            "How can engineers join the Indian Army without an exam?",
            "What is the 1.6 km run timing for Army rally?"
        ]
    })
