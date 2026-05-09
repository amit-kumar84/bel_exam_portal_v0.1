# BEL Kotdwar Examination Portal

> A secure, lockdown-style online examination platform built for the
> Bharat Electronics Limited — Kotdwar Unit (Government of India,
> Ministry of Defence — Public Sector Undertaking).
>
> **Owner / Author:** Amit Kumar
> **Copyright:** © 2026 Amit Kumar — All Rights Reserved.
> **License:** [MIT](./LICENSE)
> **Repository:** <https://github.com/amit-kumar84/bel_exam_portal_1.0>

---

## Table of Contents

1. [Overview](#overview)
2. [Key Features](#key-features)
3. [Tech Stack](#tech-stack)
4. [Folder Structure](#folder-structure)
5. [Quick Start](#quick-start)
   * [Option A — XAMPP (Windows / macOS)](#option-a--xampp-windows--macos)
   * [Option B — Linux (PHP built-in server + MariaDB)](#option-b--linux-php-built-in-server--mariadb)
   * [Option C — Docker (advanced)](#option-c--docker-advanced)
6. [Default Credentials](#default-credentials)
7. [Roles & Workflows](#roles--workflows)
8. [User Guides (PDF)](#user-guides-pdf)
9. [Configuration Reference](#configuration-reference)
10. [Database Schema (high-level)](#database-schema-high-level)
11. [Security Notes](#security-notes)
12. [Testing the Application](#testing-the-application)
13. [Troubleshooting](#troubleshooting)
14. [License & Copyright](#license--copyright)
15. [Credits](#credits)

---

## Overview

**BEL Kotdwar Examination Portal** is a self-hosted, browser-based assessment
system designed to conduct internal recruitment, promotion and training
examinations for the Kotdwar unit of BEL.  It supports three distinct user
roles — **Super Admin**, **Admin** and **Student** — and provides a
fullscreen-locked test interface with proctoring, auto-evaluation, hall-ticket
generation and comprehensive audit logging.

The portal can be deployed on a single PHP/MySQL server (XAMPP, LAMP, IIS or
any commodity hosting) and works fully **offline** — Bootstrap and
FontAwesome are bundled locally inside `assets/lib/` so it can run inside an
air-gapped/intranet environment.

## Key Features

### For Examination Administrators
- Centralised **Admin Dashboard** with real-time counters (students, exams,
  live attempts, submissions today)
- **Student Management** — create individually or via CSV/Excel bulk upload,
  auto-generate 6-character passwords, assign exams, photo upload for hall
  tickets, send credentials via SMTP (optional)
- **Exam Designer** — name/code, duration, join window, max attempts,
  start/end window, marks, bilingual (EN/HI) instructions, per-exam
  fullscreen + violation thresholds
- **Question Bank** — MCQ, multi-select, true/false, short answer and numeric
  question types; bilingual question text and options; bulk CSV upload with
  multiple template formats included
- **Live Monitor** — real-time classroom view with violation counts and
  countdown timers; classroom export (CSV / PDF); QR-code-driven candidate
  lookup
- **Results & Analytics** — per-exam result sheets, individual attempt
  inspection, downloadable PDF reports, CSV export
- **Hall Ticket / Admit Card** generator — one-click PDF with QR code and
  candidate photo

### For Super Admin (additional)
- Create/manage admin accounts with **per-section / per-action permissions**
  (matrix: students × {view, create, edit, delete}, …)
- **Per-exam admin grants** — delegate view / edit / full access of a
  specific exam to specific admins
- **Trash / Soft-delete** — restore or permanently delete archived users,
  exams, questions and admins (full audit trail)
- **Activity Logs** — every admin action is logged (actor, IP, page, JSON
  before/after payload)
- **Self-service email/password edit** protected by a developer-set
  verification question (configured in `includes/config.php`)

### For Students (Candidates)
- Login with **Roll/Staff ID + Date of Birth + Password**
- Bilingual (English / हिंदी) UI
- Live dashboard listing assigned, upcoming, active and closed exams
- Pre-exam **Instructions** screen, fullscreen lockdown takeover
- **Question Palette** with status (answered, marked, ans+mark, not answered,
  not visited)
- Auto-save of answers, mark-for-review, reaching `MAX_VIOLATIONS` triggers
  forced submission
- Instant evaluation and **My Results** view after submission
- Single-session enforcement — old session is invalidated when student logs
  in from another browser/device

### Security & Proctoring
- **Fullscreen lockdown** with tab-switch / blur / right-click / copy-paste
  detection
- Per-attempt **violation log** with type and timestamp
- CSRF tokens on every state-changing form
- BCrypt password hashing (`PASSWORD_BCRYPT`)
- Soft-delete + audit trail (no destructive deletes by default)
- One-active-session-per-student enforcement
- HTTPS-aware URL helper that respects `X-Forwarded-Proto` /
  `X-Forwarded-Host` for safe deployment behind reverse proxies / ingress
- Bundled offline assets — no third-party CDN calls at runtime

## Tech Stack

| Layer       | Technology                                              |
| ----------- | ------------------------------------------------------- |
| Server      | PHP 8.0+ (tested on PHP 8.2)                            |
| Database    | MariaDB 10.4+ / MySQL 5.7+ (utf8mb4)                    |
| Web Server  | Apache 2.4 (with `mod_rewrite`) — or PHP built-in `-S`  |
| Frontend    | Bootstrap 5.3.2 (offline) + FontAwesome 6.5.1 (offline) |
| JavaScript  | Vanilla JS (no build step)                              |
| Email       | PHPMailer-style SMTP (optional)                         |
| Reports     | HTML → PDF (browser print) + custom QR via `SimpleQRCode.php` |

## Folder Structure

```
bel_exam_portal/
├── admin/                  # Admin & Super Admin web pages
│   ├── dashboard.php
│   ├── students.php
│   ├── exams.php
│   ├── questions.php
│   ├── live-monitor.php
│   ├── monitor-exam.php
│   ├── results.php
│   ├── exam-results-view.php
│   ├── admins.php          # Super-admin only
│   ├── trash.php           # Super-admin only
│   ├── logs.php            # Super-admin only
│   ├── admit-card.php
│   ├── attempt.php / attempt-pdf.php
│   ├── export-*.php        # CSV / PDF exports
│   ├── login.php / preview-question.php
│   └── _shell_top.php / _shell_bottom.php
├── student/                # Candidate-facing pages
│   ├── login.php
│   ├── dashboard.php
│   ├── instructions.php
│   ├── take-exam.php       # Lockdown exam interface
│   ├── submit.php
│   └── results.php
├── api/                    # JSON endpoints (used by JS)
│   ├── save-answer.php     # Auto-save during exam
│   ├── violation.php       # Reports proctor events
│   ├── monitor-feed.php    # Live monitor polling
│   ├── monitor-alerts.php
│   ├── exam-grants.php
│   ├── student-dashboard-exams.php
│   ├── dashboard-data.php
│   ├── qrcode.php / qr-lookup.php
├── includes/               # Shared PHP infrastructure
│   ├── config.php          # ⇐ DB + APP + SMTP constants
│   ├── helpers.php         # auth, CSRF, URL, utils, migrations
│   ├── lang.php            # EN / HI translations
│   ├── header.php / footer.php
│   └── mailer.php
├── assets/
│   ├── css/app.css
│   ├── js/                 # Page-specific JS
│   ├── lib/                # Bootstrap + FontAwesome (offline) + QRCode
│   └── icons/              # BEL logos
├── uploads/                # Candidate photos (gitignored, .htaccess locked)
├── samples/                # Sample MCQ / student CSVs
├── bulk_formats/           # Per-question-type CSV templates
├── debug/                  # Optional self-tests (NOT for production)
├── schema.sql              # Full DB schema (drops + recreates)
├── sample_data.sql         # Demo data (5 students, 3 exams, 8 questions)
├── index.php               # Public landing page
├── forgot.php              # Password-reset (admin-issued)
├── logout.php
├── .htaccess
├── README.md               # ⇐ This file
├── LICENSE                 # MIT
└── COPYRIGHT               # © Amit Kumar — full notice
```

## Quick Start

### Option A — XAMPP (Windows / macOS)

1. **Install XAMPP** (PHP 8.0+).  Start **Apache** and **MySQL** in the XAMPP
   Control Panel.
2. Copy the entire `bel_exam_portal/` folder into `xampp/htdocs/`.
3. Open <http://localhost/phpmyadmin> → click **Import** → choose
   `bel_exam_portal/schema.sql` → **Go**.
4. *(Optional, for demo data)* Repeat the Import step for
   `bel_exam_portal/sample_data.sql`.
5. Open <http://localhost/bel_exam_portal/> in your browser.
6. Sign in as Super Admin (see [Default Credentials](#default-credentials)).

### Option B — Linux (PHP built-in server + MariaDB)

```bash
# 1. Install PHP, required extensions, MariaDB
sudo apt install -y php php-cli php-mysql php-mbstring php-xml php-curl \
                    php-gd php-zip mariadb-server

# 2. Start MariaDB
sudo systemctl enable --now mariadb

# 3. Create DB & import schema
sudo mysql -u root < /path/to/bel_exam_portal/schema.sql
# Optional demo data
sudo mysql -u root < /path/to/bel_exam_portal/sample_data.sql

# 4. Run the dev server (port 3000 in this example)
cd /path/to/bel_exam_portal
php -S 0.0.0.0:3000

# 5. Browse to http://localhost:3000/
```

### Option C — Docker (advanced)

Any PHP 8.x + MariaDB 10.x image will work.  A minimal example:

```bash
docker run -d --name belmaria  -e MARIADB_ROOT_PASSWORD= -p 3306:3306 mariadb:10.11
docker exec -i belmaria mariadb -u root < schema.sql
docker run --rm -it -v "$PWD":/app -w /app -p 3000:3000 \
       --link belmaria php:8.2-cli php -S 0.0.0.0:3000
```

> **Important:** keep the values of `DB_HOST`, `DB_USER`, `DB_PASS` and
> `DB_NAME` in `includes/config.php` aligned with your DB container.

## Default Credentials

| Role         | Identifier             | Password   | Notes                                    |
| ------------ | ---------------------- | ---------- | ---------------------------------------- |
| Super Admin  | `admin@belkotdwar.in`  | `Admin@123`| Auto-seeded on first run.  Change immediately. |
| Admin (demo) | `rajesh.sharma@belkotdwar.in`  | `Admin@123` | Only present after `sample_data.sql`. |
| Admin (demo) | `priya.verma@belkotdwar.in`    | `Admin@123` | Only present after `sample_data.sql`. |
| Student (demo) | Roll `BEL-KOT-001`, DOB `1998-03-15` | `stud01` | Only present after `sample_data.sql`. |
| Student (demo) | Roll `BEL-KOT-002`, DOB `2000-07-22` | `stud01` | Only present after `sample_data.sql`. |

**Never** ship the demo credentials to production.

## Roles & Workflows

```
                ┌──────────────────────────┐
                │       Super Admin        │
                │ (full access + audit)    │
                └────────────┬─────────────┘
        creates/manages       │ delegates per-exam access,
        admin permissions     │ trash, logs, self-edit
                              ▼
                ┌──────────────────────────┐
                │          Admin           │
                │ (scoped permissions)     │
                └────────────┬─────────────┘
        creates/manages       │ runs live monitor,
        students, exams,      │ pulls results
        questions, hall-ticks │
                              ▼
                ┌──────────────────────────┐
                │         Student          │
                │  (only own dashboard)    │
                └──────────────────────────┘
            takes assigned exams · views own results
```

## User Guides (PDF)

Step-by-step illustrated guides — **with real screenshots** — are bundled in
the [`docs/`](./docs/) folder of this repository:

| File                                    | Audience    | Pages |
| --------------------------------------- | ----------- | ----- |
| `docs/Guide_1_Super_Admin.pdf`          | Super Admin |  9    |
| `docs/Guide_2_Admin.pdf`                | Admin       |  8    |
| `docs/Guide_3_Student.pdf`              | Student     |  6    |
| `docs/BEL_Exam_Portal_Presentation.pptx`| All-hands   | 12    |

All four files are generated from `docs/build_docs.py` using ReportLab and
python-pptx and embed the live screenshots stored under
`docs/screenshots/`.  Re-run `python3 docs/build_docs.py` after any UI
change to refresh them.

## Configuration Reference

All deployment-time settings live in [`includes/config.php`](./includes/config.php):

| Constant                  | Purpose                                                |
| ------------------------- | ------------------------------------------------------ |
| `DB_HOST`, `DB_PORT`      | MySQL host / port                                      |
| `DB_NAME`                 | Database name (default `bel_exam_portal`)              |
| `DB_USER`, `DB_PASS`      | DB credentials                                         |
| `APP_NAME`                | Display name in headers / mails                        |
| `ADMIN_EMAIL`             | Super-admin seed email                                 |
| `ADMIN_PASSWORD`          | Super-admin seed password (used only on first install) |
| `APP_TIMEZONE`            | `Asia/Kolkata` by default                              |
| `MAX_VIOLATIONS`          | Global default; can be overridden per exam             |
| `SUPER_VERIFY_QUESTION`   | Developer-set self-edit verification question          |
| `SUPER_VERIFY_ANSWER_HASH`| SHA-256 hash of the lowercase-trimmed answer            |
| `SMTP_HOST` … `SMTP_PASS` | SMTP credentials (leave blank to disable mailing)      |
| `PHOTO_DIR` / `MAX_PHOTO_SIZE` | Candidate photo upload limits                     |

> When deploying behind a reverse proxy or Kubernetes ingress, the URL helper
> automatically uses `HTTPS` and the public host name from
> `X-Forwarded-Proto` / `X-Forwarded-Host` headers.

## Database Schema (high-level)

| Table                  | Purpose                                                       |
| ---------------------- | ------------------------------------------------------------- |
| `users`                | Admins **and** students (role-discriminated, soft-deletable)  |
| `admin_permissions`    | Per-admin permission matrix + view-scope flags                |
| `exams`                | Exam metadata + per-exam proctor / violation switches         |
| `exam_assignments`     | Many-to-many: students ↔ exams                                |
| `exam_admin_access`    | Per-exam delegation: admin ↔ exam (view / edit / full)        |
| `questions`            | Question bank (5 question types, bilingual)                   |
| `question_options`     | Options for MCQ / multi-select (bilingual)                    |
| `attempts`             | One row per student × exam × attempt_no                       |
| `attempt_answers`      | One row per question answered (JSON payload)                  |
| `violations`           | Proctor events captured during an attempt                     |
| `password_reset`       | One-time tokens for password reset                            |
| `admin_activity_logs`  | Full audit trail of all admin actions                         |

## Security Notes

- **Always** change the seed Super-Admin password immediately after the
  first deployment — it is intentionally well-known.
- The `debug/` folder contains developer self-tests that expose DB
  diagnostics.  **Remove it from production deployments.**
- The `.htaccess` files inside `uploads/` block direct PHP execution from
  the upload directory.  Verify that `mod_rewrite` is enabled.
- All SQL access uses prepared statements (`PDO::prepare`) — no string
  concatenation.
- Form submissions are CSRF-protected with a per-session token.
- Soft-delete is the default; permanent deletion is a Super-Admin-only,
  explicit action that is also fully logged.

## Testing the Application

A walk-through smoke test (taking ~5 minutes) is provided below.  After
importing `schema.sql` **and** `sample_data.sql`:

```bash
# Health check
curl -I http://localhost:3000/index.php          # → 200 OK

# Admin login (replace cookie jar path as needed)
curl -c jar.txt -L -X POST http://localhost:3000/admin/login.php \
     -d "_csrf=$(curl -s -c jar.txt http://localhost:3000/admin/login.php \
                 | grep -oP 'name=\"_csrf\" value=\"\K[^\"]+')" \
     -d "identifier=admin@belkotdwar.in" \
     -d "password=Admin@123"
curl -b jar.txt http://localhost:3000/admin/dashboard.php | head -20
```

A scripted Playwright run that captures all 15 documentation screenshots
lives in `docs/build_docs.py` (function `capture_screenshots`).

## Troubleshooting

| Symptom                                              | Likely cause / Fix                                                                                                            |
| ---------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| Red “Database Connection Failed” banner              | `DB_HOST` / `DB_USER` / `DB_PASS` mismatch, or MySQL not running.  Verify in `includes/config.php`.                            |
| Cannot login as Super Admin                          | Run `schema.sql`; the bootstrap row is auto-created on first `db()` call.                                                     |
| Student dashboard 404 (`/student/student/...`)       | `base_url()` mis-detected the app folder.  Fixed in v1.0 — pull latest.                                                       |
| “Old session already running on another browser”     | Expected — single-session enforcement.  Click **End old session and login**.                                                  |
| SMTP warning banner                                  | Set `SMTP_HOST` (and credentials) in `includes/config.php`.  Mailing is disabled by default.                                  |
| Bootstrap / FontAwesome not loading offline          | Ensure `assets/lib/bootstrap` and `assets/lib/fontawesome` were copied along with the rest.                                   |
| `403 Forbidden` on uploaded photos                   | Apache must be configured to follow symlinks; `uploads/.htaccess` only blocks PHP execution, not image serving.               |

## License & Copyright

```
© 2026 Amit Kumar — All Rights Reserved.
Released under the MIT License — see LICENSE for the full text and
COPYRIGHT for the detailed notice (trademarks, third-party components).
```

## Credits

- **Author / Maintainer:** Amit Kumar (<https://github.com/amit-kumar84>)
- BEL logo & branding: © Bharat Electronics Limited (used illustratively).
- Bootstrap, FontAwesome, QRCode.js, PHP, MariaDB — © their respective
  copyright holders.

---

> Last updated: **06 May 2026**
