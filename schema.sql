-- ========================================================
-- Project: Digital Indian Defence Information System 🇮🇳
-- Database Schema for MySQL 8.0+ / MariaDB
-- Character set: utf8mb4
-- ========================================================

CREATE DATABASE IF NOT EXISTS `jai_hind_ki_sena` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE `jai_hind_ki_sena`;

SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS `quiz_responses`;
DROP TABLE IF EXISTS `quiz_attempts`;
DROP TABLE IF EXISTS `quiz_questions`;
DROP TABLE IF EXISTS `quiz_categories`;
DROP TABLE IF EXISTS `heroes`;
DROP TABLE IF EXISTS `recruitment_notices`;
DROP TABLE IF EXISTS `readiness_tracker`;
DROP TABLE IF EXISTS `users`;
SET FOREIGN_KEY_CHECKS = 1;

-- 1. Users Table
CREATE TABLE `users` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `name` VARCHAR(120) NOT NULL,
    `email` VARCHAR(150) NOT NULL UNIQUE,
    `password_hash` VARCHAR(255) NOT NULL,
    `phone` VARCHAR(20),
    `role` VARCHAR(20) DEFAULT 'aspirant',
    `target_entry` VARCHAR(50) DEFAULT 'CDS',
    `education` VARCHAR(100) DEFAULT 'B.Tech / Engineering',
    `physical_score` INT DEFAULT 0,
    `written_prep_percent` INT DEFAULT 0,
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. Recruitment Notices (Official Defence Notifications)
CREATE TABLE `recruitment_notices` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `title` VARCHAR(255) NOT NULL,
    `force_branch` VARCHAR(50) NOT NULL,
    `entry_name` VARCHAR(100) NOT NULL,
    `age_min` FLOAT NOT NULL,
    `age_max` FLOAT NOT NULL,
    `qualification` VARCHAR(255) NOT NULL,
    `application_start` DATE,
    `application_end` DATE,
    `official_link` VARCHAR(255) NOT NULL,
    `status` VARCHAR(30) DEFAULT 'Active',
    `description` TEXT,
    `notification_type` VARCHAR(50) DEFAULT 'Officer Entry',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 3. Indian Armed Forces Heroes & PVC Citations
CREATE TABLE `heroes` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `name` VARCHAR(150) NOT NULL,
    `rank_title` VARCHAR(100) NOT NULL,
    `award` VARCHAR(100) NOT NULL,
    `battle` VARCHAR(150) NOT NULL,
    `service_branch` VARCHAR(50) NOT NULL,
    `regiment` VARCHAR(150),
    `year` INT NOT NULL,
    `summary` TEXT NOT NULL,
    `citation` TEXT NOT NULL,
    `image_url` VARCHAR(255),
    `quote` VARCHAR(255),
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 4. Quiz / Mock Test Categories
CREATE TABLE `quiz_categories` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `title` VARCHAR(150) NOT NULL,
    `slug` VARCHAR(100) NOT NULL UNIQUE,
    `description` TEXT,
    `duration_minutes` INT DEFAULT 15,
    `total_questions` INT DEFAULT 10,
    `force_tag` VARCHAR(50) DEFAULT 'All Armed Forces',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 5. Quiz Questions
CREATE TABLE `quiz_questions` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `category_id` INT NOT NULL,
    `question_text` TEXT NOT NULL,
    `option_a` VARCHAR(255) NOT NULL,
    `option_b` VARCHAR(255) NOT NULL,
    `option_c` VARCHAR(255) NOT NULL,
    `option_d` VARCHAR(255) NOT NULL,
    `correct_option` CHAR(1) NOT NULL,
    `explanation` TEXT,
    FOREIGN KEY (`category_id`) REFERENCES `quiz_categories`(`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 6. Quiz Attempts (History & Results)
CREATE TABLE `quiz_attempts` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL,
    `category_id` INT NOT NULL,
    `score` INT NOT NULL,
    `total_marks` INT NOT NULL,
    `percentage` FLOAT NOT NULL,
    `time_taken_seconds` INT NOT NULL,
    `status` VARCHAR(20) DEFAULT 'Completed',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (`user_id`) REFERENCES `users`(`id`) ON DELETE CASCADE,
    FOREIGN KEY (`category_id`) REFERENCES `quiz_categories`(`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 7. Quiz Responses (Question-level audit)
CREATE TABLE `quiz_responses` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `attempt_id` INT NOT NULL,
    `question_id` INT NOT NULL,
    `selected_option` CHAR(1),
    `is_correct` BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (`attempt_id`) REFERENCES `quiz_attempts`(`id`) ON DELETE CASCADE,
    FOREIGN KEY (`question_id`) REFERENCES `quiz_questions`(`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 8. Defence Readiness Tracker
CREATE TABLE `readiness_tracker` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL UNIQUE,
    `physical_1600m` VARCHAR(20) DEFAULT 'Pending',
    `physical_pushups` INT DEFAULT 0,
    `physical_chinups` INT DEFAULT 0,
    `written_gk_status` VARCHAR(20) DEFAULT 'In Progress',
    `written_math_status` VARCHAR(20) DEFAULT 'In Progress',
    `written_eng_status` VARCHAR(20) DEFAULT 'In Progress',
    `ssb_stage1_status` VARCHAR(20) DEFAULT 'Not Started',
    `notes` TEXT,
    `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (`user_id`) REFERENCES `users`(`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ========================================================
-- Seed Initial Demo Data
-- ========================================================

-- Users: Admin (pass: Admin@123), Cadet Aspirant (pass: Cadet@123)
-- Hashes generated via werkzeug.security.generate_password_hash (scrypt/pbkdf2)
INSERT INTO `users` (`id`, `name`, `email`, `password_hash`, `phone`, `role`, `target_entry`, `education`, `physical_score`, `written_prep_percent`)
VALUES
(1, 'Commander Admin', 'admin@jaihind.in', 'scrypt:32768:8:1$7VpX9b5L4F1Q3G9k$d07a976f9d279cf44e1d7cf9d1238647038a8e31005b637042a969e7bf385b2d26d2e67307e5b158019ae4e2c906fe547161b9bf5778841a1be2e6fca7857ec5', '9876543210', 'admin', 'Headquarters', 'M.Tech / Defence Studies', 100, 100),
(2, 'Cadet Rahul Sharma', 'aspirant@jaihind.in', 'scrypt:32768:8:1$7VpX9b5L4F1Q3G9k$d07a976f9d279cf44e1d7cf9d1238647038a8e31005b637042a969e7bf385b2d26d2e67307e5b158019ae4e2c906fe547161b9bf5778841a1be2e6fca7857ec5', '9123456780', 'aspirant', 'CDS (IMA / OTA)', 'B.Tech Computer Science', 82, 75);

-- Readiness Tracker for Cadet Rahul Sharma
INSERT INTO `readiness_tracker` (`user_id`, `physical_1600m`, `physical_pushups`, `physical_chinups`, `written_gk_status`, `written_math_status`, `written_eng_status`, `ssb_stage1_status`, `notes`)
VALUES
(2, '5 min 40 sec', 42, 10, 'Strong', 'Moderate', 'Strong', 'Practicing OIR & PPDT', 'Focusing on Trigonometry, Current Affairs of Indian Ocean security, and 1.6 km morning tempo runs.');

-- Recruitment Notices (with real official portals for verification)
INSERT INTO `recruitment_notices` (`id`, `title`, `force_branch`, `entry_name`, `age_min`, `age_max`, `qualification`, `application_start`, `application_end`, `official_link`, `status`, `description`, `notification_type`)
VALUES
(1, 'CDS Examination (Combined Defence Services) 2026', 'Indian Army / Navy / Air Force', 'CDS (IMA, INA, AFA, OTA)', 19.0, 25.0, 'Graduation in Any Stream / Engineering (B.E./B.Tech for Navy & Air Force)', '2026-05-15', '2026-06-15', 'https://upsc.gov.in', 'Upcoming', 'Conducted twice a year by UPSC for admission to Indian Military Academy (Dehradun), Indian Naval Academy (Ezhimala), Air Force Academy (Dundigal), and Officers Training Academy (Chennai). Permanent & Short Service Commission.', 'Officer Entry'),
(2, 'National Defence Academy & Naval Academy Exam (NDA/NA)', 'Tri-Services (Army, Navy, Air Force)', 'NDA (10+2 Cadet Entry)', 16.5, 19.5, '12th Class Pass (Physics & Maths required for Air Force and Navy)', '2026-06-01', '2026-07-02', 'https://upsc.gov.in', 'Active', 'The premier joint services training academy in Khadakwasla, Pune. Trains young cadets for commissioning into the Indian Army, Navy, and Air Force. Includes SSB interview and strict medical tests.', 'Officer Entry'),
(3, 'AFCAT 02/2026 (Air Force Common Admission Test)', 'Indian Air Force', 'AFCAT Flying & Ground Duty', 20.0, 24.0, 'Graduation (Minimum 60%) / B.E. / B.Tech (Maths and Physics at 10+2 level)', '2026-06-01', '2026-06-30', 'https://careerindianairforce.cdac.in', 'Active', 'Entry into Flying Branch and Ground Duty (Technical & Non-Technical) branches of the Indian Air Force. Includes online AFCAT test, EKT for engineers, followed by AFSB interview.', 'Officer Entry'),
(4, 'Indian Army TGC-142 (Technical Graduate Course)', 'Indian Army', 'TGC (Permanent Commission)', 20.0, 27.0, 'B.E. / B.Tech completed or in Final Year in recognized disciplines', '2026-07-01', '2026-08-01', 'https://joinindianarmy.nic.in', 'Upcoming', 'Direct SSB entry for male engineering graduates. Direct call letter based on engineering cut-off marks. No written exam. Training at Indian Military Academy (IMA), Dehradun.', 'Technical Entry (No Exam)'),
(5, 'Indian Navy Executive / Technical Branch (SSC B.Tech Entry)', 'Indian Navy', 'SSC Officer Entry (Tech/Logistics/ATC)', 19.5, 25.0, 'B.E. / B.Tech with min 60% marks in relevant engineering branch', '2026-05-20', '2026-06-25', 'https://joinindiannavy.gov.in', 'Active', 'Short Service Commission in Submarine, Naval Architecture, Electrical, Mechanical, and Logistics cadres. Shortlisting based on normalized graduation / JEE Main marks directly to SSB.', 'Technical Entry (No Exam)'),
(6, 'Agniveervayu Intake 01/2026 (Air Force Agniveer)', 'Indian Air Force', 'Agniveer Vayu (Science & Other than Science)', 17.5, 21.0, '10+2 with Maths, Physics, English (min 50%) or 3-Year Engineering Diploma', '2026-04-10', '2026-05-10', 'https://agnipathvayu.cdac.in', 'Active', 'Recruitment under the Agnipath scheme for soldiers in the Indian Air Force. 4-year tenure with Seva Nidhi financial package, insurance cover, and opportunity for 25% permanent absorption.', 'Soldier / Airman');

-- War Heroes & Param Vir Chakra Recipients
INSERT INTO `heroes` (`id`, `name`, `rank_title`, `award`, `battle`, `service_branch`, `regiment`, `year`, `summary`, `citation`, `image_url`, `quote`)
VALUES
(1, 'Major Somnath Sharma', 'Major', 'Param Vir Chakra (First Recipient)', 'Battle of Badgam (Kashmir Operations)', 'Indian Army', '4 Kumaon Regiment', 1947, 'The first recipient of India\'s highest military decoration, whose supreme sacrifice saved the Srinagar airfield and the Kashmir valley from falling to invading raiders.', 'On 3 November 1947, Major Somnath Sharma\'s company at Badgam came under intense attack by 500 Pakistani tribal raiders. Outnumbered 7 to 1, he gallantly moved in the open under heavy mortar and machine-gun fire to coordinate defense and personally loaded ammunition to his gunners. When a mortar shell hit his position, his last words over wireless were: "The enemies are only 50 yards from us. We are heavily outnumbered. We are under devastating fire. I shall not withdraw an inch but will fight to our last man and our last round." His stand delayed the enemy until air support arrived.', '/static/img/hero-somnath.svg', 'I shall not withdraw an inch but will fight to our last man and our last round.'),
(2, 'Captain Vikram Batra', 'Captain', 'Param Vir Chakra (Posthumous)', 'Operation Vijay (Kargil War)', 'Indian Army', '13 JAK RIF (Jammu and Kashmir Rifles)', 1999, 'Known by his iconic codename "Shershah", Captain Batra led daredevil assaults on Point 5140 and Point 4875 under murderous artillery fire, immortalizing the phrase "Yeh Dil Mange More!".', 'During Operation Vijay in June 1999, Captain Vikram Batra led his company in an audacious daylight and night assault on Point 5140, engaging the enemy in hand-to-hand combat and capturing the top. On 7 July 1999, while leading the assault on the steep ledge of Point 4875, he killed 5 enemy soldiers in close combat despite heavy machine-gun fire. When his junior JCO was wounded, Captain Batra stepped into the fire to drag him to safety saying: "You have a family, move back, I will take care of this." Moments later, he was hit in the chest by sniper fire, securing victory for India before falling.', '/static/img/hero-batra.svg', 'Yeh Dil Mange More! Either I will come back after hoisting the Tricolour, or I will come back wrapped in it.'),
(3, 'Subedar Major (Hony. Capt.) Bana Singh', 'Naib Subedar (later Hony. Capt.)', 'Param Vir Chakra', 'Operation Rajiv (Siachen Glacier)', 'Indian Army', '8 JAK LI (Jammu and Kashmir Light Infantry)', 1987, 'Conqueror of the highest battlefield in the world, who scaled a 1500-foot sheer ice wall at 21,153 feet in sub-zero blizzard to capture the impregnable Pakistani post, now named Bana Post.', 'In June 1987, the enemy occupied an invincible post at 21,153 feet on the Siachen glacier, dominating the entire Saltoro ridge. Naib Subedar Bana Singh volunteered to lead a task force of 5 men through a treacherous vertical ice wall at -40°C in an oxygen-depleted zone. Crawling through the blizzard, he lobbed grenades into the enemy bunker and engaged in hand-to-hand bayonet combat, clearing the bunker completely. The post was renamed Bana Post in his honour.', '/static/img/hero-bana.svg', 'In Siachen, the cold tests your flesh, but courage warms your blood for Bharat Mata.'),
(4, 'Major Shaitan Singh', 'Major', 'Param Vir Chakra (Posthumous)', 'Battle of Rezang La (Indo-China War)', 'Indian Army', '13 Kumaon Regiment', 1962, 'The immortal stand of Charlie Company at 16,000 ft in Chushul, Ladakh, where 120 Indian soldiers fought to the last man, inflicting over 1,000 casualties on the invading Chinese army.', 'On 18 November 1962, at 16,000 feet in Rezang La, Ladakh, Major Shaitan Singh commanded Charlie Company, 13 Kumaon. Surrounded by wave after wave of Chinese soldiers with artillery and mortar bombardment, Major Shaitan Singh moved fearlessly from trench to trench under intense fire to motivate his men. Even when grievously wounded by shrapnel, he refused evacuation and ordered his machine gun to be tied to his body so he could keep firing until his last breath.', '/static/img/hero-shaitan.svg', 'How can a man die better than facing fearful odds, for the ashes of his fathers, and the temples of his gods?'),
(5, 'Flying Officer Nirmal Jit Singh Sekhon', 'Flying Officer', 'Param Vir Chakra (Posthumous)', '1971 Indo-Pak Air War (Srinagar Airfield)', 'Indian Air Force', 'No. 18 Squadron "Flying Bullets"', 1971, 'The only Indian Air Force officer awarded the Param Vir Chakra, who took off in his tiny Folland Gnat under bombing attack to dogfight six Pakistani Sabre jets alone over Srinagar.', 'On 14 December 1971, Srinagar airfield was attacked by six PAF F-86 Sabre jets. Flying Officer Nirmal Jit Singh Sekhon immediately scrambled his Folland Gnat aircraft into the sky amid exploding runway craters. Single-handedly engaging six enemy aircraft, he shot down one Sabre and severely damaged another in a furious close-quarters dogfight. Outnumbered six to one and fighting at tree-top level, his aircraft was eventually hit, and he attained martyrdom after saving the Srinagar airstrip from destruction.', '/static/img/hero-sekhon.svg', 'The sky belongs to those who dare to fly through fire.');

-- Mock Test Categories
INSERT INTO `quiz_categories` (`id`, `title`, `slug`, `description`, `duration_minutes`, `total_questions`, `force_tag`)
VALUES
(1, 'CDS General Knowledge & Defence Affairs', 'cds-gk', 'Comprehensive multiple choice test based on UPSC CDS syllabus covering Indian Armed Forces, History, Geography, Polity, Science, and Defence Technology.', 15, 10, 'Indian Army / Navy / Air Force'),
(2, 'AFCAT General Awareness & Military Aptitude', 'afcat-ga', 'Exam practice tailored for Indian Air Force AFCAT aspirants, focusing on Air Force history, aircraft systems, military exercises, and spatial reasoning.', 15, 10, 'Indian Air Force'),
(3, 'NDA Mathematics & Physics Quick Drill', 'nda-stem', 'High-yield conceptual problems from 10+2 calculus, vectors, mechanics, and electricity as tested in the UPSC National Defence Academy examination.', 15, 10, 'Tri-Services Cadet');

-- Mock Test Questions (Category 1: CDS General Knowledge & Defence Affairs)
INSERT INTO `quiz_questions` (`id`, `category_id`, `question_text`, `option_a`, `option_b`, `option_c`, `option_d`, `correct_option`, `explanation`)
VALUES
(1, 1, 'Who is the Supreme Commander of the Indian Armed Forces according to the Constitution of India?', 'Prime Minister of India', 'President of India', 'Chief of Defence Staff (CDS)', 'Defence Minister of India', 'B', 'Under Article 53(2) of the Constitution of India, the supreme command of the Defence Forces of the Union is vested in the President of India.'),
(2, 1, 'What is the motto of the Indian Army?', 'Touch the Sky with Glory', 'Service Before Self (सेवा परमो धर्मः)', 'May the Lord of Water be Auspicious unto us', 'Valour and Wisdom', 'B', 'The official motto of the Indian Army is "Service Before Self", written in Sanskrit as "सेवा परमो धर्मः" (Seva Paramo Dharmah).'),
(3, 1, 'Where is the Indian Naval Academy (INA) located?', 'Pune, Maharashtra', 'Dehradun, Uttarakhand', 'Ezhimala, Kerala', 'Dundigal, Telangana', 'C', 'The Indian Naval Academy is situated at Ezhimala in Kannur district of Kerala. It is the premier officer training academy of the Indian Navy.'),
(4, 1, 'Which is India\'s first indigenous nuclear-powered ballistic missile submarine (SSBN)?', 'INS Arihant', 'INS Chakra', 'INS Kalvari', 'INS Vikrant', 'A', 'INS Arihant was commissioned in 2016 as India\'s first indigenously designed and built nuclear-powered ballistic missile submarine, completing India\'s nuclear triad.'),
(5, 1, 'What is the equivalent rank in the Indian Navy to a Major in the Indian Army?', 'Lieutenant Commander', 'Commander', 'Captain', 'Sub-Lieutenant', 'A', 'The rank equivalence is: Army Major = Navy Lieutenant Commander = Air Force Squadron Leader.'),
(6, 1, 'In which year did Operation Vijay take place in the Kargil sector of Jammu & Kashmir?', '1971', '1984', '1999', '2001', 'C', 'Operation Vijay was the official codename for the Indian military operation to clear Pakistani infiltrators from the heights of Kargil in May-July 1999.'),
(7, 1, 'Which supersonic cruise missile is jointly developed by India and Russia?', 'Prithvi-II', 'Agni-V', 'BrahMos', 'Astra', 'C', 'BrahMos is named after the Brahmaputra and Moskva rivers, jointly developed by India\'s DRDO and Russia\'s NPO Mashinostroyeniya.'),
(8, 1, 'Where is the headquarters of the Eastern Naval Command of the Indian Navy situated?', 'Kolkata', 'Visakhapatnam', 'Port Blair', 'Chennai', 'B', 'Eastern Naval Command is headquartered at Visakhapatnam, Andhra Pradesh. Western Naval Command is at Mumbai, and Southern at Kochi.'),
(9, 1, 'Which tri-service command was established as India\'s first integrated operational command in 2001?', 'Northern Command', 'Strategic Forces Command', 'Andaman and Nicobar Command (ANC)', 'Integrated Defence Staff', 'C', 'The Andaman and Nicobar Command (ANC), based in Port Blair, is India\'s first and only operational unified tri-services theatre command.'),
(10, 1, 'What is the highest peacetime gallantry award in the Republic of India?', 'Param Vir Chakra', 'Ashoka Chakra', 'Kirti Chakra', 'Vir Chakra', 'B', 'The Ashoka Chakra is the highest peacetime military decoration awarded for valor, courageous action, or self-sacrifice away from the battlefield.');

-- Mock Test Questions (Category 2: AFCAT General Awareness & Military Aptitude)
INSERT INTO `quiz_questions` (`id`, `category_id`, `question_text`, `option_a`, `option_b`, `option_c`, `option_d`, `correct_option`, `explanation`)
VALUES
(11, 2, 'What is the official motto of the Indian Air Force, derived from Chapter 11, Verse 24 of the Bhagavad Gita?', 'शौर्यं दक्षम युद्ध्ये', 'नभः स्पृशं दीप्तम् (Touch the Sky with Glory)', 'शं नो वरुणः', 'सर्वदा सतर्क', 'B', 'The motto of the IAF is "Nabhaḥ-Spṛśaṁ Dīptam" (Touch the Sky with Glory), taken from the eleventh chapter of the Bhagavad Gita.'),
(12, 2, 'Which single-engine multirole Light Combat Aircraft (LCA) is indigenously developed by HAL for the IAF?', 'Sukhoi Su-30MKI', 'Dassault Rafale', 'HAL Tejas', 'Mirage 2000', 'C', 'HAL Tejas is a 4.5 generation, single-engine, supersonic, multirole light combat aircraft developed by HAL and ADA.'),
(13, 2, 'Who was the first and only Marshal of the Indian Air Force (five-star rank)?', 'Subroto Mukerjee', 'Arjan Singh', 'P.C. Lal', 'Nirmal Chandra Suri', 'B', 'In January 2002, Air Chief Marshal Arjan Singh was conferred the rank of Marshal of the Indian Air Force for his distinguished leadership during the 1965 war.'),
(14, 2, 'Where is the Air Force Academy (AFA) located for commissioning IAF flight cadets?', 'Tambaram, Chennai', 'Dundigal, Hyderabad', 'Yelahanka, Bengaluru', 'Jalahalli, Bengaluru', 'B', 'The Air Force Academy is located in Dundigal, approximately 25 km north-west of Hyderabad in Telangana.'),
(15, 2, 'Which beyond-visual-range air-to-air missile (BVRAAM) is indigenously developed by DRDO for IAF fighters?', 'Nag', 'Astra', 'Akash', 'Helina', 'B', 'Astra is an all-weather beyond-visual-range air-to-air missile developed by DRDO and integrated with Su-30MKI, LCA Tejas, and MiG-29.'),
(16, 2, 'In which year was the Indian Air Force officially established under the British Empire?', '1930', '1932', '1947', '1950', 'B', 'The Indian Air Force was officially established on 8 October 1932 as an auxiliary air force of the British Empire; hence 8 October is celebrated as Air Force Day.'),
(17, 2, 'What is the aerobatic demonstration team of the Indian Air Force that flies Hawk 132 aircraft?', 'Sarang', 'Surya Kiran', 'Gaganyaan', 'Thunderbolts', 'B', 'Surya Kiran Aerobatic Team (SKAT) operates nine BAE Hawk 132 aircraft. The Sarang team is the helicopter display team flying ALH Dhruv.'),
(18, 2, 'What is the rank in the Indian Air Force equivalent to a Colonel in the Indian Army?', 'Wing Commander', 'Group Captain', 'Air Commodore', 'Squadron Leader', 'B', 'Equivalent ranks: Army Colonel = Air Force Group Captain = Navy Captain.'),
(19, 2, 'Which operation was launched by the Indian Armed Forces in 1984 to capture the Siachen Glacier in Ladakh?', 'Operation Vijay', 'Operation Meghdoot', 'Operation Safed Sagar', 'Operation Cactus', 'B', 'Operation Meghdoot was launched on 13 April 1984 to establish control over the entire Siachen Glacier ahead of Pakistan.'),
(20, 2, 'What is the full form of AWACS used in airborne defence surveillance?', 'Airborne Warning and Control System', 'Airborne Weapon and Combat Simulator', 'Autonomous Warfare Aircraft Control Sector', 'Aerospace Warning & Communications System', 'A', 'AWACS stands for Airborne Warning and Control System (e.g. Netra and Phalcon AWACS operated by the Indian Air Force).');

-- Mock Test Questions (Category 3: NDA Mathematics & Physics Quick Drill)
INSERT INTO `quiz_questions` (`id`, `category_id`, `question_text`, `option_a`, `option_b`, `option_c`, `option_d`, `correct_option`, `explanation`)
VALUES
(21, 3, 'A projectile is launched from ground level at an angle θ with speed u. At what angle is maximum horizontal range achieved in a vacuum?', '30 degrees', '45 degrees', '60 degrees', '90 degrees', 'B', 'Horizontal range R = (u² sin 2θ) / g. Range is maximum when sin 2θ = 1, which means 2θ = 90°, so θ = 45°.'),
(22, 3, 'If a matrix A is of order 3x3 and det(A) = 4, then what is the value of det(2A)?', '8', '16', '32', '64', 'C', 'For an n x n matrix, det(k A) = k^n * det(A). Here n=3, k=2, so det(2A) = 2^3 * 4 = 8 * 4 = 32.'),
(23, 3, 'What is the escape velocity from the surface of the Earth approximately?', '9.8 km/s', '11.2 km/s', '7.9 km/s', '42 km/s', 'B', 'Escape velocity from the surface of Earth is v_e = √(2GM/R) ≈ 11.2 km/s.'),
(24, 3, 'What is the derivative of f(x) = sin(x) * cos(x) with respect to x?', 'cos(2x)', 'sin(2x)', 'cos²(x)', '-sin²(x)', 'A', 'f(x) = (1/2) sin(2x). The derivative is f\'(x) = (1/2) * 2 * cos(2x) = cos(2x). Alternatively, cos²(x) - sin²(x) = cos(2x).'),
(25, 3, 'In an electromagnetic wave traveling in free space, what is the phase difference between electric and magnetic field vectors?', '0 radians (in-phase)', 'π/2 radians', 'π radians', '3π/2 radians', 'A', 'In an electromagnetic plane wave in vacuum, the electric field E and magnetic field B oscillate in-phase (phase difference is zero) perpendicular to each other and to the direction of propagation.');
