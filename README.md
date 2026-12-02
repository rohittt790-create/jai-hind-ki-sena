# jai-hind-ki-sena

**Digital Indian Defence Information System 🇮🇳** — *The Ultimate Defence Aspirants & Engineering Cadet Portal*

A full-stack Python & Flask web application designed to guide Indian Armed Forces aspirants through officer and cadet recruitment pathways, real-time eligibility evaluation, Computer-Based Testing (CBT), physical readiness tracking, military training & battalion deployment intelligence, the Sena Mitra AI assistant, and the 20-hero Param Vir Chakra Hall of Fame.

---

## ✨ Key Features

- **Armed Forces Structure & Ranks (`/forces`):** Operational commands, academies, combat platforms, and 10-tier officer rank equivalencies across the Indian Army, Indian Navy, and Indian Air Force.
- **Recruitment Notification Bulletin (`/recruitment`):** Branch-filtered official defence openings with direct government portal links.
- **Interactive Eligibility Checker (`/eligibility`):** Real-time JSON API (`/api/check-eligibility`) evaluating age, gender, education, and aggregate marks across 8 defence entries (NDA, CDS, AFCAT, Army TGC, Army SSC Tech, Navy SSC Tech, Agniveer, Territorial Army).
- **CBT Mock Test Simulator (`/quiz/`):** Timed Computer-Based Test console with live MM:SS countdown, interactive Question Palette, auto-submission, and detailed solution explanations.
- **Param Vir Chakra Hall of Fame (`/heroes`):** Complete archive of 20 Param Vir Chakra heroes with local portraits, era filters (1947–1962, 1965 & 1971, 1987 & Kargil 1999), quotes, and official citations.
- **Training Academies, Battalion Postings & Base Life (`/training-and-bases`):** Coverage of NDA, IMA, OTA, INA, AFA, specialist warfare schools (HAWS, CIJWS, Belgaum, PTS Agra), border deployments (Siachen, LoC, Ladakh LAC, Tawang, Thar), and cantonment operations.
- **Cadet HQ Dashboard (`/dashboard/`) & Fitness Guide (`/fitness`):** Physical readiness scoring (1.6 km run, push-ups, chin-ups), BMI calculator, 14-day conditioning plan, and CBT attempt history.
- **Sena Mitra AI Assistant (`/chatbot/`):** Floating chat drawer & full-page advisor answering SSB 5-day procedure, 15 OLQs, engineering entries, physical standards, and base-life queries.
- **Headquarters Admin Console (`/admin/`):** Role-Based Access Control (RBAC) with full CRUD for users, recruitment notices, heroes, and MCQ question banks.
- **Dual-Engine Database Resilience:** Automatically connects to MySQL 8.0+ or falls back seamlessly to local SQLite3 (`jai_hind_ki_sena.db`).

---

## 🚀 Quick Start

```bash
# 1. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the application
python3 app.py
```

Open **http://localhost:5050** in your browser.

### 🔑 Demo Accounts
- **Headquarters Admin:** `admin@jaihind.in` / `Admin@123`
- **Cadet Aspirant:** `aspirant@jaihind.in` / `Cadet@123`

---

## 📄 Included Project Artifacts
- [Jai_Hind_Ki_Sena_Project_Report.pdf](Jai_Hind_Ki_Sena_Project_Report.pdf) — 40-page printable A4 Technical Project Report
- [Jai_Hind_Ki_Sena_Presentation.pptx](Jai_Hind_Ki_Sena_Presentation.pptx) — 13-slide widescreen PowerPoint presentation
