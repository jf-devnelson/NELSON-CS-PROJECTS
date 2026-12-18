# ============================================================
# JOB HUNTER - SKILLS-ONLY LEVEL 6 EDITION (VERIFIED & TESTED)
# ============================================================
# Standard-library only: NO pip install required.
#
# What this program does:
#   1. Stores your Level 6 Computer Science skills-only profile
#      (work experience intentionally removed)
#   2. Searches startups, companies, NGOs, government portals,
#      ATS career systems (Greenhouse, Lever, Workable, Ashby,
#      Breezy, Recruitee), intakes/cohorts, and remote boards
#   3. Resolves redirect URLs to extract direct application links
#   4. Filters out senior/high-experience listings
#   5. Scores matches strictly on Level 6 CS skills & education
#   6. Automatically upgrades any older job_hunter.db schema
#   7. Saves jobs to an offline SQLite database (job_hunter.db)
#   8. Exports direct links to CSV (matched_jobs.csv)
#   9. Generates a standalone offline HTML file (matched_jobs.html)
#      you can double-click and open anytime without internet
#  10. Includes a local web dashboard and automated scheduler
# ============================================================

import csv
import hashlib
import html
import re
import sqlite3
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer

try:
    from zoneinfo import ZoneInfo
    KENYA_TZ = ZoneInfo("Africa/Nairobi")
except Exception:
    KENYA_TZ = None

# ============================================================
# 1. OUTPUT FILES (ALL SAVED LOCALLY FOR OFFLINE ACCESS)
# ============================================================

DB_FILE = "job_hunter.db"
CSV_FILE = "matched_jobs.csv"
HTML_FILE = "matched_jobs.html"


# ============================================================
# 2. YOUR SKILLS-ONLY LEVEL 6 COMPUTER SCIENCE PROFILE
# ============================================================
# Work experience is intentionally omitted so matching is
# driven 100% by your Level 6 CS competencies and coursework.
# ============================================================

PROFILE = {
    "name": "Geofrey Nelson",
    "country": "Kenya",
    "education": {
        "qualification": "Diploma in Computer Science",
        "level": "TVET CDACC CBET Level 6",
        "status": "Coursework completed; awaiting final certificate",
        "keywords": [
            "diploma in computer science",
            "computer science level 6",
            "tvet cdacc",
            "cbet level 6",
            "diploma in information technology",
            "diploma in ict",
            "computer science"
        ]
    },
    "locations": [
        "Kenya",
        "Nairobi",
        "Kisumu",
        "Nakuru",
        "Eldoret",
        "Mombasa",
        "Kisii",
        "Nyamira",
        "Konza",
        "Remote",
        "Work From Home",
        "WFH",
        "Anywhere",
        "Africa",
        "EMEA",
        "Global",
        "Worldwide"
    ],
    "roles": [
        # IT, Intake & Technical Support
        "IT Support",
        "ICT Support",
        "Technical Support",
        "Helpdesk",
        "Help Desk",
        "Service Desk",
        "Application Support",
        "Systems Support",
        "IT Operations Support",
        "IT Support Technician",
        "IT Support Assistant",
        "IT Officer",
        "ICT Officer",
        "IT Assistant",
        "ICT Assistant",
        "Desktop Support",
        "Computer Technician",
        "Hardware Technician",
        "Systems Administrator",
        "Linux Support",
        "Windows Support",
        "Customer Support Engineer",
        "Product Support",
        "Intake Specialist",
        "Technical Intake",

        # Networking & Distributed Systems
        "Network Support",
        "Network Technician",
        "Network Administrator",
        "NOC Support",
        "NOC Technician",
        "Junior Network Engineer",
        "Network Operations",
        "Infrastructure Support",

        # Software & Web Development
        "Junior Software Developer",
        "Software Developer",
        "Junior Software Engineer",
        "Software Engineer",
        "Web Developer",
        "Backend Developer",
        "Full Stack Developer",
        "Python Developer",
        "Junior Python Developer",
        "JavaScript Developer",
        "Node.js Developer",
        "Java Developer",
        "VB.NET Developer",
        "PHP Developer",
        "API Developer",
        "Systems Analyst",

        # Database & Data Operations
        "Database Support",
        "Database Technician",
        "Junior Database Administrator",
        "SQL Developer",
        "Database Assistant",
        "Data Support",
        "Data Operations",
        "Data Entry",

        # Applied AI & Data Analysis
        "Junior Python AI Developer",
        "Machine Learning Intern",
        "AI Intern",
        "AI Trainer",
        "Data Annotation",
        "Data Annotator",
        "Prompt Evaluator",
        "Junior Data Analyst",
        "Data Technician",

        # Internships, Intakes & Graduate Trainee
        "IT Intern",
        "ICT Intern",
        "Software Development Intern",
        "Technical Trainee",
        "Graduate Trainee",
        "Industrial Attachment",
        "Attachment Intake",
        "Internship Intake",
        "Cohort Intake",
        "Apprenticeship"
    ],
    "skills": [
        # Programming & Application Development
        "Python",
        "VB.NET",
        "Java",
        "JavaScript",
        "HTML",
        "CSS",
        "SQL",
        "Object Oriented Programming",
        "OOP",

        # Web Development & API Integration
        "PHP",
        "Express.js",
        "Node.js",
        "REST API",
        "APIs",
        "JSON",
        "Backend Development",
        "Web Development",
        "Responsive Design",

        # Database Design & Management
        "MySQL",
        "PostgreSQL",
        "MongoDB",
        "Database Management",
        "Database Design",
        "Relational Databases",
        "SQL Queries",

        # Systems Analysis & Algorithms
        "Systems Analysis",
        "Information Systems",
        "Algorithms",
        "Data Structures",
        "Software Engineering",

        # Applied AI & Machine Learning
        "Artificial Intelligence",
        "Machine Learning",
        "Predictive Modelling",
        "Regression",
        "Classification",

        # Data Analysis & Visualization
        "Pandas",
        "NumPy",
        "Matplotlib",
        "Scikit-learn",
        "Data Analysis",
        "Data Visualization",

        # Networking, OS & Computer Architecture
        "Computer Networking",
        "Distributed Systems",
        "Computer Architecture",
        "Operating Systems",
        "TCP/IP",
        "IP Addressing",
        "DNS",
        "Network Troubleshooting",
        "Linux",
        "Ubuntu",
        "Windows",
        "Command Line",

        # IT Support & Hardware/Electronics
        "Technical Troubleshooting",
        "Hardware Maintenance",
        "Software Installation",
        "Basic Electronics",
        "System Configuration",
        "Desktop Support",

        # Creative & Digital Tools
        "Graphic Design",
        "Video Editing",
        "Git",
        "GitHub",
        "Docker"
    ],
    "portfolio": {
        "github": "https://github.com/jf-devnelson",
        "website": "https://jf-devnelson.github.io/geoffrey-nelson-portfolio/",
        "linkedin": "https://www.linkedin.com/in/geofrey-nelson"
    }
}


# ============================================================
# 3. EXPANDED SEARCH STRATEGY
#    (Hidden ATS Portals, Intakes, Community Feeds, Startups,
#     Companies, NGOs, Gov, IT Depts & Global Remote Boards)
# ============================================================

SEARCH_QUERIES = [
    # 1. Hidden Applicant Tracking Systems (Where Companies & Startups Post First)
    "site:boards.greenhouse.io junior developer OR technical support OR remote",
    "site:jobs.lever.co technical support OR junior engineer OR remote",
    "site:apply.workable.com IT support OR junior developer OR remote",
    "site:jobs.ashbyhq.com support engineer OR junior developer remote",
    "site:breezy.hr IT support OR junior developer remote",
    "site:recruitee.com technical support OR junior developer remote",

    # 2. Kenyan Intakes, Industrial Attachments & Graduate Cohorts
    "industrial attachment intake Kenya computer science OR ICT",
    "ICT internship intake Kenya",
    "graduate trainee intake Kenya IT OR computer science",
    "software engineering bootcamp OR apprenticeship intake Kenya",
    "TVET industrial attachment ICT Kenya",
    "government ICT internship intake Kenya PSC",

    # 3. Kenyan Job Boards & Aggregators
    "site:myjobmag.co.ke IT support OR software developer OR ICT officer",
    "site:brightermonday.co.ke junior developer OR IT support OR ICT",
    "site:fuzu.com Kenya IT support OR software engineer OR ICT intern",
    "site:corporatestaffing.co.ke IT jobs OR ICT assistant OR developer",
    "site:careerjet.co.ke diploma computer science OR junior IT",
    "site:ihub.co.ke jobs developer OR IT OR tech",

    # 4. Kenyan Startups, Fintechs & Tech Hubs
    "Kenya tech startups hiring junior developer OR IT support",
    "Nairobi startups software developer intern OR Python developer",
    "fintech jobs Kenya junior developer OR application support",
    "Konza Technopolis ICT jobs OR software developer",
    "Andela OR Turing OR Toptal junior developer Kenya",

    # 5. Direct Company & Enterprise Career Pages (.co.ke / .com)
    "site:*.co.ke/careers IT support OR ICT officer OR developer",
    "site:*.co.ke/vacancies ICT OR computer science OR technical support",
    "telecommunications IT jobs Kenya Safaricom OR Airtel OR Telkom",
    "banks IT support vacancies Kenya KCB OR Equity OR NCBA OR Co-op",
    "data centres IT technician jobs Kenya",

    # 6. NGOs & International Organizations in Kenya
    "site:reliefweb.int Kenya IT support OR ICT officer OR data",
    "NGO ICT vacancies Kenya diploma computer science",
    "United Nations Nairobi IT intern OR ICT assistant",
    "One Acre Fund Kenya IT support OR technician",

    # 7. Government Institutions & Public Sector (Kenya)
    "site:psckjobs.go.ke ICT OR computer science",
    "site:*.go.ke ICT officer OR IT support vacancies",
    "county government ICT assistant OR IT support vacancies Kenya",
    "universities Kenya ICT technician OR systems support vacancies",

    # 8. Core Role & Skill Searches (Kenya)
    "entry level IT support jobs Kenya diploma",
    "ICT support assistant vacancies Kenya",
    "junior technical support jobs Kenya",
    "application support analyst Kenya",
    "junior network technician jobs Kenya",
    "junior software developer jobs Kenya",
    "Python developer entry level Kenya",
    "junior backend developer Node.js OR PHP Kenya",
    "SQL database support jobs Kenya",
    "junior data analyst Python Kenya",

    # 9. Global Remote & AI / Async Work (Often Missed in Standard Searches)
    "remote junior Python developer worldwide",
    "remote IT support technician entry level",
    "remote technical support specialist Africa OR EMEA",
    "remote application support engineer junior",
    "remote junior web developer JavaScript OR PHP",
    "remote database support SQL",
    "AI trainer OR data annotation remote Python",
    "site:weworkremotely.com support OR junior developer",
    "site:remoteok.com support OR python OR junior",
    "site:wellfound.com junior developer OR technical support remote",
    "site:himalayas.app technical support OR junior developer remote",
    "site:workingnomads.com development OR support"
]

# Direct Live RSS Feeds from Remote, Tech & Startup Job Boards
DIRECT_RSS_FEEDS = [
    ("RemoteOK Dev", "https://remoteok.com/remote-dev-jobs.rss"),
    ("RemoteOK Support", "https://remoteok.com/remote-support-jobs.rss"),
    ("WeWorkRemotely Programming", "https://weworkremotely.com/categories/remote-programming-jobs.rss"),
    ("WeWorkRemotely Support", "https://weworkremotely.com/categories/remote-customer-support-jobs.rss"),
    ("Jobicy Tech", "https://jobicy.com/feed/newjobs"),
    ("Remotive Software Dev", "https://remotive.com/remote-jobs/software-dev/feed"),
    ("Remotive Customer Support", "https://remotive.com/remote-jobs/customer-support/feed")
]


# ============================================================
# 4. FILTERING RULES (BLOCK SENIOR / HIGH-EXPERIENCE ROLES)
# ============================================================

JOB_WORDS = [
    "job", "jobs", "vacancy", "vacancies", "career", "careers",
    "hiring", "recruitment", "position", "role", "developer",
    "technician", "support", "engineer", "assistant", "internship",
    "attachment", "intake", "trainee", "entry level", "junior",
    "graduate", "recruiting", "officer", "analyst", "administrator",
    "cohort", "apprentice", "annotator", "trainer"
]

EXCLUDE_WORDS = [
    "senior director",
    "chief technology officer",
    "cto",
    "head of department",
    "head of it",
    "head of ict",
    "professor",
    "lecturer",
    "principal engineer",
    "staff engineer",
    "senior manager",
    "director of engineering",
    "vp of engineering",
    "5+ years",
    "6+ years",
    "7+ years",
    "8+ years",
    "10+ years",
    "5 years experience",
    "6 years experience",
    "7 years experience",
    "8 years experience",
    "10 years experience",
    "masters degree required",
    "phd required"
]


# ============================================================
# 5. HELPER UTILITIES
# ============================================================

def now_eat():
    if KENYA_TZ is not None:
        return datetime.now(KENYA_TZ).strftime("%Y-%m-%d %H:%M:%S EAT")
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def normalize(text):
    text = html.unescape(text or "")
    text = re.sub(r"\s+", " ", text)
    return text.strip().lower()


def clean_html(text):
    text = html.unescape(text or "")
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def contains_term(text, term):
    text_norm = normalize(text)
    term_norm = normalize(term)
    if not term_norm:
        return False
    if len(term_norm) <= 4:
        pattern = r"(?<![a-z0-9])" + re.escape(term_norm) + r"(?![a-z0-9])"
        return bool(re.search(pattern, text_norm))
    return term_norm in text_norm

def export_offline_files(conn):
    print()
    print("=" * 72)
    print("STEP 4 - GENERATING OFFLINE FILES (CSV & STANDALONE HTML)")
    print("=" * 72)

    rows = conn.execute("""
        SELECT
            title, direct_link, link, source, published, score,
            location_match, role_matches, skill_matches,
            education_match, entry_level_match, description, first_seen
        FROM jobs
        WHERE score >= 40
        ORDER BY score DESC, first_seen DESC
    """).fetchall()

    headers = [
        "Title", "Direct_Link", "Fallback_Link", "Source", "Published",
        "Match_Score", "Locations", "Matched_Roles", "Matched_CS_Skills",
        "Education_Match", "Entry_Level_Friendly", "Summary", "First_Seen"
    ]

    csv_target = CSV_FILE
    try:
        with open(csv_target, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(rows)
    except PermissionError:
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_target = f"matched_jobs_{stamp}.csv"
        print(f"[WARNING] '{CSV_FILE}' is open in another program (like Excel).")
        print(f"[FALLBACK] Saving to '{csv_target}' instead...")
        with open(csv_target, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(rows)

    cards_html = []
    for idx, r in enumerate(rows, 1):
        (
            title, direct_link, link, source, published, score,
            locations, roles, skills, edu, entry, desc, first_seen
        ) = r
        best_url = direct_link or link or "#"
        badge_color = "#1b7e3c" if score >= 70 else "#b86e00"
        cards_html.append(f"""
        <div class="card">
            <div class="card-header">
                <span class="rank">#{idx}</span>
                <a class="job-title" href="{html.escape(best_url, quote=True)}" target="_blank" rel="noopener">
                    {html.escape(title)}
                </a>
                <span class="score" style="background:{badge_color};">Score: {score}/100</span>
            </div>
            <div class="meta">
                <strong>Source:</strong> {html.escape(source or 'Web')} &nbsp;|&nbsp;
                <strong>Location:</strong> {html.escape(locations or 'Kenya / Remote')} &nbsp;|&nbsp;
                <strong>Published:</strong> {html.escape(published or 'Recent')}
            </div>
            <div class="tags">
                <strong>Matched Roles:</strong> {html.escape(roles or 'General CS / IT')}<br>
                <strong>Matched Level 6 Skills:</strong> {html.escape(skills or 'Core CS')}
            </div>
            <p class="desc">{html.escape((desc or '')[:280])}...</p>
            <div class="actions">
                <a class="btn" href="{html.escape(best_url, quote=True)}" target="_blank" rel="noopener">
                    Open Direct Link &rarr;
                </a>
                <span class="url-preview">{html.escape(best_url[:85])}</span>
            </div>
        </div>
        """)

    offline_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Geofrey Nelson - Level 6 CS Job Matches (Offline Report)</title>
<style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
           background: #f0f2f5; color: #1c1e21; margin: 0; padding: 20px; }}
    .container {{ max-width: 960px; margin: 0 auto; }}
    .header {{ background: #0f172a; color: #fff; padding: 24px; border-radius: 10px; margin-bottom: 20px; }}
    .header h1 {{ margin: 0 0 8px 0; font-size: 24px; }}
    .header p {{ margin: 4px 0; color: #cbd5e1; font-size: 14px; }}
    .card {{ background: #fff; border-radius: 8px; padding: 18px; margin-bottom: 14px;
             box-shadow: 0 1px 3px rgba(0,0,0,0.1); border-left: 5px solid #2563eb; }}
    .card-header {{ display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }}
    .rank {{ font-weight: bold; color: #64748b; }}
    .job-title {{ font-size: 18px; font-weight: 600; color: #1d4ed8; text-decoration: none; flex: 1; }}
    .job-title:hover {{ text-decoration: underline; }}
    .score {{ color: #fff; padding: 4px 10px; border-radius: 20px; font-size: 13px; font-weight: bold; }}
    .meta {{ font-size: 13px; color: #475569; margin: 8px 0; }}
    .tags {{ font-size: 13px; background: #f8fafc; padding: 10px; border-radius: 6px; margin: 8px 0; line-height: 1.5; }}
    .desc {{ font-size: 14px; color: #334155; margin: 10px 0; }}
    .actions {{ display: flex; align-items: center; gap: 12px; margin-top: 10px; flex-wrap: wrap; }}
    .btn {{ background: #2563eb; color: #fff; padding: 8px 14px; border-radius: 6px;
            text-decoration: none; font-size: 13px; font-weight: 600; }}
    .btn:hover {{ background: #1d4ed8; }}
    .url-preview {{ font-size: 12px; color: #64748b; word-break: break-all; }}
</style>
</head>
<body>
<div class="container">
    <div class="header">
        <h1>Tailored Job Matches — Geofrey Nelson</h1>
        <p><strong>Qualification:</strong> Diploma in Computer Science (TVET CDACC CBET Level 6) | <strong>Mode:</strong> Skills-Only Alignment</p>
        <p><strong>Generated:</strong> {now_eat()} | <strong>Total Matches:</strong> {len(rows)} | <strong>Offline Ready</strong></p>
    </div>
    {''.join(cards_html) if cards_html else '<p>No matches found yet. Run the script while connected to the internet to populate this file.</p>'}
</div>
</body>
</html>
"""
    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(offline_html)

    print(f"[SAVED] Offline Spreadsheet: {csv_target} ({len(rows)} rows)")
    print(f"[SAVED] Offline Web Report:  {HTML_FILE} (Double-click anytime to view offline)")
    print(f"[SAVED] Offline Database:    {DB_FILE}")

def unique(items):
    result = []
    seen = set()
    for item in items:
        key = normalize(item)
        if key and key not in seen:
            seen.add(key)
            result.append(item)
    return result


def job_id(title, link):
    raw = normalize(title) + "|" + normalize(link)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def extract_direct_link(raw_url, description_html=""):
    """
    Extract a direct employer/job-board URL from RSS wrappers
    or HTML descriptions.
    """
    if not raw_url:
        return ""

    hrefs = re.findall(r'href=["\'](https?://[^"\']+)["\']', description_html or "")
    for href in hrefs:
        if "news.google.com" not in href and "google.com" not in href:
            return html.unescape(href)

    parsed = urllib.parse.urlparse(raw_url)
    qs = urllib.parse.parse_qs(parsed.query)
    for param in ("url", "q", "u", "dest"):
        if param in qs and qs[param]:
            candidate = qs[param][0]
            if candidate.startswith("http"):
                return candidate

    return raw_url


def resolve_final_url(url, timeout=8):
    """
    Follow HTTP redirects (e.g. Google News -> Direct Employer Site)
    to retrieve the true direct URL when available.
    """
    if not url or "news.google.com" not in url:
        return url
    try:
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            }
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            final_url = resp.geturl()
            if final_url and "news.google.com" not in final_url:
                return final_url
    except Exception:
        pass
    return url


# ============================================================
# 6. DATABASE SETUP (WITH AUTOMATIC FULL SCHEMA MIGRATION)
# ============================================================

REQUIRED_COLUMNS = {
    "id": "TEXT PRIMARY KEY",
    "title": "TEXT NOT NULL DEFAULT ''",
    "link": "TEXT",
    "direct_link": "TEXT",
    "source": "TEXT",
    "published": "TEXT",
    "description": "TEXT",
    "location_match": "TEXT",
    "role_matches": "TEXT",
    "skill_matches": "TEXT",
    "education_match": "INTEGER DEFAULT 0",
    "entry_level_match": "INTEGER DEFAULT 0",
    "score": "INTEGER DEFAULT 0",
    "status": "TEXT DEFAULT 'new'",
    "first_seen": "TEXT",
    "last_seen": "TEXT"
}


def init_database():
    conn = sqlite3.connect(DB_FILE)
    cols_sql = ",\n            ".join(
        f"{col} {col_type}" for col, col_type in REQUIRED_COLUMNS.items()
    )
    conn.execute(f"CREATE TABLE IF NOT EXISTS jobs (\n            {cols_sql}\n        )")

    # Automatically add any missing columns if an older job_hunter.db exists
    existing_cols = {
        row[1] for row in conn.execute("PRAGMA table_info(jobs)").fetchall()
    }
    for col, col_type in REQUIRED_COLUMNS.items():
        if col not in existing_cols and col != "id":
            safe_type = col_type.replace("PRIMARY KEY", "").replace("NOT NULL", "")
            conn.execute(f"ALTER TABLE jobs ADD COLUMN {col} {safe_type}")

    conn.commit()
    return conn


# ============================================================
# 7. FETCHING & PARSING RSS FEEDS
# ============================================================

def build_google_news_url(query):
    params = {
        "q": query,
        "hl": "en",
        "gl": "KE",
        "ceid": "KE:en"
    }
    return "https://news.google.com/rss/search?" + urllib.parse.urlencode(params)


def fetch_url(url, timeout=15):
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; JobHunterLevel6/3.1)"
        }
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


def parse_rss(xml_bytes, default_source="Web Search"):
    jobs = []
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError:
        return jobs

    for item in root.findall(".//item"):
        title = item.findtext("title", default="").strip()
        raw_link = item.findtext("link", default="").strip()
        raw_desc = item.findtext("description", default="")
        description = clean_html(raw_desc)
        published = item.findtext("pubDate", default="").strip()

        source_node = item.find("source")
        if source_node is not None and source_node.text:
            source = source_node.text.strip()
        else:
            source = default_source

        direct_link = extract_direct_link(raw_link, raw_desc)

        if title or raw_link:
            jobs.append({
                "title": title,
                "link": raw_link,
                "direct_link": direct_link,
                "description": description,
                "published": published,
                "source": source
            })

    return jobs


def collect_jobs():
    print()
    print("=" * 72)
    print("STEP 1 - SEARCHING ATS PORTALS, INTAKES, STARTUPS, NGOS, GOV & REMOTE")
    print("=" * 72)

    all_jobs = []
    successful = 0
    total_sources = len(SEARCH_QUERIES) + len(DIRECT_RSS_FEEDS)

    # 1. Search Direct Remote & Tech RSS Feeds
    for name, feed_url in DIRECT_RSS_FEEDS:
        try:
            data = fetch_url(feed_url)
            jobs = parse_rss(data, default_source=name)
            all_jobs.extend(jobs)
            successful += 1
            print(f"[OK] Feed:  {name:<35} {len(jobs)} posts")
        except Exception as err:
            print(f"[SKIP] Feed: {name:<34} {type(err).__name__}")

    # 2. Search Targeted Queries across ATS, Intakes, Startups, NGOs & Gov
    for query in SEARCH_QUERIES:
        try:
            url = build_google_news_url(query)
            data = fetch_url(url)
            jobs = parse_rss(data, default_source="Web Search")
            all_jobs.extend(jobs)
            successful += 1
            print(f"[OK] Query: {query[:36]:<36} {len(jobs)} posts")
        except Exception as err:
            print(f"[SKIP] Query: {query[:35]:<35} {type(err).__name__}")

    # Deduplicate
    seen = set()
    cleaned = []
    for job in all_jobs:
        key = normalize(job["direct_link"] or job["link"]) or normalize(job["title"])
        if key and key not in seen:
            seen.add(key)
            cleaned.append(job)

    print()
    print(f"Successful sources: {successful}/{total_sources}")
    print(f"Unique job listings collected: {len(cleaned)}")
    return cleaned


# ============================================================
# 8. SKILLS-ONLY LEVEL 6 MATCHING & SCORING ENGINE
# ============================================================

def looks_like_job(job):
    text = normalize(job["title"] + " " + job["description"])
    has_job_word = any(word in text for word in JOB_WORDS)
    has_exclusion = any(word in text for word in EXCLUDE_WORDS)
    return has_job_word and not has_exclusion


def find_role_matches(text):
    return unique([r for r in PROFILE["roles"] if contains_term(text, r)])


def find_skill_matches(text):
    return unique([s for s in PROFILE["skills"] if contains_term(text, s)])


def find_location_matches(text):
    return unique([loc for loc in PROFILE["locations"] if contains_term(text, loc)])


def check_education_match(text):
    text_norm = normalize(text)
    edu_terms = [
        "diploma",
        "computer science",
        "computer studies",
        "information technology",
        "information systems",
        "ict",
        "tvet",
        "level 6",
        "technical diploma",
        "bachelor",
        "degree in computer"
    ]
    return any(term in text_norm for term in edu_terms)


def check_entry_level_match(text):
    text_norm = normalize(text)
    entry_terms = [
        "entry level",
        "entry-level",
        "no experience",
        "without experience",
        "fresh graduate",
        "fresh graduates",
        "graduate trainee",
        "trainee",
        "intern",
        "internship",
        "attachment",
        "intake",
        "cohort",
        "apprentice",
        "junior",
        "0-1 year",
        "0 to 1 year",
        "0-2 years",
        "1 year experience",
        "diploma eligible"
    ]
    return any(term in text_norm for term in entry_terms)


def calculate_score(job):
    """
    Score out of 100 based strictly on Level 6 CS alignment:
      - Target Role Match:      30 pts
      - Technical Skills Match: 35 pts (7 pts per skill, up to 5 skills)
      - Location / Remote:      15 pts
      - Education / Diploma:    10 pts
      - Entry-Level / Intake:   10 pts
    """
    text = normalize(job["title"] + " " + job["description"])

    roles = find_role_matches(text)
    skills = find_skill_matches(text)
    locations = find_location_matches(text)
    edu = check_education_match(text)
    entry = check_entry_level_match(text)

    score = 0
    if roles:
        score += 30
    score += min(len(skills) * 7, 35)
    if locations:
        score += 15
    if edu:
        score += 10
    if entry:
        score += 10

    return {
        "score": score,
        "roles": roles,
        "skills": skills,
        "locations": locations,
        "education": edu,
        "entry_level": entry
    }


def analyze_jobs(jobs):
    print()
    print("=" * 72)
    print("STEP 2 - ANALYZING & RESOLVING DIRECT LINKS")
    print("=" * 72)

    results = []
    for job in jobs:
        if not looks_like_job(job):
            continue

        match = calculate_score(job)
        # Require at least one target role OR 2+ matching CS skills
        if not match["roles"] and len(match["skills"]) < 2:
            continue

        result = dict(job)
        result.update(match)
        results.append(result)

    results.sort(
        key=lambda x: (x["score"], len(x["skills"]), x["published"]),
        reverse=True
    )

    print("Resolving direct application links for top matches...")
    for item in results[:40]:
        item["direct_link"] = resolve_final_url(item["direct_link"])

    print(f"Tailored Level 6 CS matches found: {len(results)}")
    return results


# ============================================================
# 9. SAVE TO OFFLINE DATABASE & EXPORT OFFLINE FILES
# ============================================================

def save_jobs(conn, jobs):
    print()
    print("=" * 72)
    print("STEP 3 - SAVING TO OFFLINE DATABASE")
    print("=" * 72)

    new_count = 0
    updated_count = 0
    timestamp = now_eat()

    for job in jobs:
        jid = job_id(job["title"], job["direct_link"] or job["link"])
        existing = conn.execute("SELECT id FROM jobs WHERE id = ?", (jid,)).fetchone()

        if existing:
            conn.execute("""
                UPDATE jobs
                SET title = ?, link = ?, direct_link = ?, source = ?,
                    published = ?, description = ?, location_match = ?,
                    role_matches = ?, skill_matches = ?, education_match = ?,
                    entry_level_match = ?, score = ?, last_seen = ?
                WHERE id = ?
            """, (
                job["title"], job["link"], job["direct_link"], job["source"],
                job["published"], job["description"], ", ".join(job["locations"]),
                ", ".join(job["roles"]), ", ".join(job["skills"]),
                int(job["education"]), int(job["entry_level"]),
                job["score"], timestamp, jid
            ))
            updated_count += 1
        else:
            conn.execute("""
                INSERT INTO jobs (
                    id, title, link, direct_link, source, published, description,
                    location_match, role_matches, skill_matches, education_match,
                    entry_level_match, score, status, first_seen, last_seen
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                jid, job["title"], job["link"], job["direct_link"], job["source"],
                job["published"], job["description"], ", ".join(job["locations"]),
                ", ".join(job["roles"]), ", ".join(job["skills"]),
                int(job["education"]), int(job["entry_level"]),
                job["score"], "new", timestamp, timestamp
            ))
            new_count += 1

    conn.commit()
    print(f"New vacancies added: {new_count}")
    print(f"Existing vacancies updated: {updated_count}")


def export_offline_files(conn):
    print()
    print("=" * 72)
    print("STEP 4 - GENERATING OFFLINE FILES (CSV & STANDALONE HTML)")
    print("=" * 72)

    rows = conn.execute("""
        SELECT
            title, direct_link, link, source, published, score,
            location_match, role_matches, skill_matches,
            education_match, entry_level_match, description, first_seen
        FROM jobs
        WHERE score >= 40
        ORDER BY score DESC, first_seen DESC
    """).fetchall()

    headers = [
        "Title", "Direct_Link", "Fallback_Link", "Source", "Published",
        "Match_Score", "Locations", "Matched_Roles", "Matched_CS_Skills",
        "Education_Match", "Entry_Level_Friendly", "Summary", "First_Seen"
    ]
    with open(CSV_FILE, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        for r in rows:
            writer.writerow(r)

    cards_html = []
    for idx, r in enumerate(rows, 1):
        (
            title, direct_link, link, source, published, score,
            locations, roles, skills, edu, entry, desc, first_seen
        ) = r
        best_url = direct_link or link or "#"
        badge_color = "#1b7e3c" if score >= 70 else "#b86e00"
        cards_html.append(f"""
        <div class="card">
            <div class="card-header">
                <span class="rank">#{idx}</span>
                <a class="job-title" href="{html.escape(best_url, quote=True)}" target="_blank" rel="noopener">
                    {html.escape(title)}
                </a>
                <span class="score" style="background:{badge_color};">Score: {score}/100</span>
            </div>
            <div class="meta">
                <strong>Source:</strong> {html.escape(source or 'Web')} &nbsp;|&nbsp;
                <strong>Location:</strong> {html.escape(locations or 'Kenya / Remote')} &nbsp;|&nbsp;
                <strong>Published:</strong> {html.escape(published or 'Recent')}
            </div>
            <div class="tags">
                <strong>Matched Roles:</strong> {html.escape(roles or 'General CS / IT')}<br>
                <strong>Matched Level 6 Skills:</strong> {html.escape(skills or 'Core CS')}
            </div>
            <p class="desc">{html.escape((desc or '')[:280])}...</p>
            <div class="actions">
                <a class="btn" href="{html.escape(best_url, quote=True)}" target="_blank" rel="noopener">
                    Open Direct Link &rarr;
                </a>
                <span class="url-preview">{html.escape(best_url[:85])}</span>
            </div>
        </div>
        """)

    offline_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Geofrey Nelson - Level 6 CS Job Matches (Offline Report)</title>
<style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
           background: #f0f2f5; color: #1c1e21; margin: 0; padding: 20px; }}
    .container {{ max-width: 960px; margin: 0 auto; }}
    .header {{ background: #0f172a; color: #fff; padding: 24px; border-radius: 10px; margin-bottom: 20px; }}
    .header h1 {{ margin: 0 0 8px 0; font-size: 24px; }}
    .header p {{ margin: 4px 0; color: #cbd5e1; font-size: 14px; }}
    .card {{ background: #fff; border-radius: 8px; padding: 18px; margin-bottom: 14px;
             box-shadow: 0 1px 3px rgba(0,0,0,0.1); border-left: 5px solid #2563eb; }}
    .card-header {{ display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }}
    .rank {{ font-weight: bold; color: #64748b; }}
    .job-title {{ font-size: 18px; font-weight: 600; color: #1d4ed8; text-decoration: none; flex: 1; }}
    .job-title:hover {{ text-decoration: underline; }}
    .score {{ color: #fff; padding: 4px 10px; border-radius: 20px; font-size: 13px; font-weight: bold; }}
    .meta {{ font-size: 13px; color: #475569; margin: 8px 0; }}
    .tags {{ font-size: 13px; background: #f8fafc; padding: 10px; border-radius: 6px; margin: 8px 0; line-height: 1.5; }}
    .desc {{ font-size: 14px; color: #334155; margin: 10px 0; }}
    .actions {{ display: flex; align-items: center; gap: 12px; margin-top: 10px; flex-wrap: wrap; }}
    .btn {{ background: #2563eb; color: #fff; padding: 8px 14px; border-radius: 6px;
            text-decoration: none; font-size: 13px; font-weight: 600; }}
    .btn:hover {{ background: #1d4ed8; }}
    .url-preview {{ font-size: 12px; color: #64748b; word-break: break-all; }}
</style>
</head>
<body>
<div class="container">
    <div class="header">
        <h1>Tailored Job Matches — Geofrey Nelson</h1>
        <p><strong>Qualification:</strong> Diploma in Computer Science (TVET CDACC CBET Level 6) | <strong>Mode:</strong> Skills-Only Alignment</p>
        <p><strong>Generated:</strong> {now_eat()} | <strong>Total Matches:</strong> {len(rows)} | <strong>Offline Ready</strong></p>
    </div>
    {''.join(cards_html) if cards_html else '<p>No matches found yet. Run the script while connected to the internet to populate this file.</p>'}
</div>
</body>
</html>
"""
    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(offline_html)

    print(f"[SAVED] Offline Spreadsheet: {CSV_FILE} ({len(rows)} rows)")
    print(f"[SAVED] Offline Web Report:  {HTML_FILE} (Double-click anytime to view offline)")
    print(f"[SAVED] Offline Database:    {DB_FILE}")


# ============================================================
# 10. DISPLAY TOP RESULTS IN TERMINAL
# ============================================================

def print_results(conn, limit=25):
    print()
    print("=" * 72)
    print(f"STEP 5 - TOP {limit} DIRECT-LINK MATCHES FOR YOUR LEVEL 6 PROFILE")
    print("=" * 72)

    rows = conn.execute("""
        SELECT title, score, source, location_match, role_matches, skill_matches, direct_link, link
        FROM jobs
        WHERE score >= 40
        ORDER BY score DESC, first_seen DESC
        LIMIT ?
    """, (limit,)).fetchall()

    if not rows:
        print("No matching jobs stored yet. Ensure internet is connected and run again.")
        return

    for idx, row in enumerate(rows, 1):
        title, score, source, locs, roles, skills, direct_link, link = row
        best_url = direct_link or link
        print(f"\n{idx}. {title}  [Score: {score}/100]")
        print(f"   Source:      {source}")
        print(f"   Location:    {locs or 'Kenya / Remote'}")
        print(f"   Roles:       {roles or 'General CS'}")
        print(f"   CS Skills:   {skills or 'Core CS'}")
        print(f"   Direct Link: {best_url}")


# ============================================================
# 11. LOCAL DASHBOARD & SCHEDULER
# ============================================================

class DashboardHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            with open(HTML_FILE, "rb") as f:
                content = f.read()
        except FileNotFoundError:
            content = b"<h1>No offline report found yet. Run python job_hunter.py first.</h1>"

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, format, *args):
        return


def start_dashboard(port=8000):
    server = HTTPServer(("127.0.0.1", port), DashboardHandler)
    print(f"\nDashboard running at http://127.0.0.1:{port} (Press Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nDashboard stopped.")
    finally:
        server.server_close()


def run_once():
    print("\n" + "#" * 72)
    print("#   JOB HUNTER - LEVEL 6 COMPUTER SCIENCE (SKILLS-ONLY EDITION)")
    print("#" * 72)

    conn = init_database()
    jobs = collect_jobs()
    if jobs:
        analyzed = analyze_jobs(jobs)
        save_jobs(conn, analyzed)
    else:
        print("\nNo live posts fetched. Exporting existing offline database records...")

    export_offline_files(conn)
    print_results(conn)
    conn.close()

    print("\n" + "#" * 72)
    print("#   DONE! Open 'matched_jobs.html' or 'matched_jobs.csv' anytime offline.")
    print("#" * 72)


def schedule(interval_hours):
    seconds = interval_hours * 3600
    print(f"\nScheduled search active: running every {interval_hours} hour(s). Press Ctrl+C to stop.")
    while True:
        try:
            run_once()
            print(f"\nSleeping for {interval_hours} hour(s)...")
            time.sleep(seconds)
        except KeyboardInterrupt:
            print("\nScheduler stopped.")
            break


def main():
    if len(sys.argv) == 1:
        run_once()
        return

    cmd = sys.argv[1].lower()
    if cmd == "dashboard":
        start_dashboard()
    elif cmd == "schedule" and len(sys.argv) >= 3:
        schedule(float(sys.argv[2]))
    else:
        print("Usage:")
        print("  python job_hunter.py              # Run search & generate offline files")
        print("  python job_hunter.py dashboard    # View matches in local browser")
        print("  python job_hunter.py schedule 6   # Auto-run every 6 hours")


if __name__ == "__main__":
    main()
