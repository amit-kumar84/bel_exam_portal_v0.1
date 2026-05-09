"""
================================================================================
 BEL Kotdwar Examination Portal — Documentation Builder
--------------------------------------------------------------------------------
 Generates the three role-specific PDF user guides AND the all-hands PPTX
 presentation, embedding the live screenshots stored under ./screenshots/.

 Owner   : Amit Kumar
 Copyright: (c) 2026 Amit Kumar — All Rights Reserved.
 License : MIT  (see ../LICENSE)
================================================================================

Usage:
    cd bel_exam_portal/docs
    python3 build_docs.py

Produces (in this folder):
    Guide_1_Super_Admin.pdf
    Guide_2_Admin.pdf
    Guide_3_Student.pdf
    BEL_Exam_Portal_Presentation.pptx
"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.units import cm, inch
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle
)
from PIL import Image as PILImage

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

ROOT = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(ROOT, "screenshots")
NAVY = HexColor("#0E2A47")
BLUE = HexColor("#00A9E0")
SAFFRON = HexColor("#FF9933")
GREEN = HexColor("#138808")
GREY = HexColor("#475569")

# ---- Common Paragraph styles ----------------------------------------------
styles = getSampleStyleSheet()

H_TITLE = ParagraphStyle("h_title", parent=styles["Title"], fontName="Helvetica-Bold",
                         fontSize=24, leading=28, textColor=NAVY, spaceAfter=4)
H_SUB   = ParagraphStyle("h_sub", parent=styles["Normal"], fontName="Helvetica",
                         fontSize=11, leading=14, textColor=GREY, spaceAfter=18)
H1      = ParagraphStyle("h1", parent=styles["Heading1"], fontName="Helvetica-Bold",
                         fontSize=16, leading=20, textColor=NAVY, spaceBefore=14, spaceAfter=8)
H2      = ParagraphStyle("h2", parent=styles["Heading2"], fontName="Helvetica-Bold",
                         fontSize=13, leading=17, textColor=BLUE, spaceBefore=10, spaceAfter=6)
BODY    = ParagraphStyle("body", parent=styles["Normal"], fontName="Helvetica",
                         fontSize=10.5, leading=15, textColor=HexColor("#1f2937"),
                         spaceAfter=6, alignment=TA_LEFT)
BULLET  = ParagraphStyle("bullet", parent=BODY, leftIndent=14, bulletIndent=4,
                         spaceAfter=3)
CAPTION = ParagraphStyle("cap", parent=BODY, fontSize=9, leading=11,
                         textColor=GREY, alignment=TA_CENTER, spaceAfter=12)
COVER_BIG = ParagraphStyle("coverbig", parent=styles["Title"],
                           fontName="Helvetica-Bold", fontSize=30, leading=36,
                           textColor=NAVY, spaceAfter=12, alignment=TA_CENTER)


# ---- Helpers ---------------------------------------------------------------
def fitted_image(path, max_w_cm=16.0, max_h_cm=10.0):
    """Return a ReportLab Image scaled to fit the given box, preserving aspect."""
    if not os.path.exists(path):
        return Paragraph(f"<i>[Missing screenshot: {os.path.basename(path)}]</i>", BODY)
    with PILImage.open(path) as im:
        w, h = im.size
    aspect = w / h
    max_w_pt = max_w_cm * cm
    max_h_pt = max_h_cm * cm
    if (max_w_pt / aspect) <= max_h_pt:
        out_w, out_h = max_w_pt, max_w_pt / aspect
    else:
        out_w, out_h = max_h_pt * aspect, max_h_pt
    return Image(path, width=out_w, height=out_h)


def header_footer(canvas, doc):
    canvas.saveState()
    # Header
    canvas.setFillColor(NAVY)
    canvas.rect(0, A4[1] - 1.4*cm, A4[0], 1.4*cm, fill=1, stroke=0)
    canvas.setFillColor(SAFFRON)
    canvas.rect(0, A4[1] - 1.45*cm, A4[0], 0.05*cm, fill=1, stroke=0)
    canvas.setFillColor(HexColor("#ffffff"))
    canvas.setFont("Helvetica-Bold", 11)
    canvas.drawString(1.5*cm, A4[1] - 0.95*cm, "BEL KOTDWAR — EXAMINATION PORTAL")
    canvas.setFont("Helvetica", 8.5)
    canvas.drawRightString(A4[0] - 1.5*cm, A4[1] - 0.95*cm,
                           "© 2026 Amit Kumar — All Rights Reserved.")
    # Footer
    canvas.setFillColor(GREY)
    canvas.setFont("Helvetica", 8)
    canvas.drawString(1.5*cm, 0.9*cm,
                      "Owner: Amit Kumar  ·  License: MIT  ·  v1.0  ·  06 May 2026")
    canvas.drawRightString(A4[0] - 1.5*cm, 0.9*cm, f"Page {doc.page}")
    canvas.setStrokeColor(NAVY)
    canvas.line(1.5*cm, 1.2*cm, A4[0] - 1.5*cm, 1.2*cm)
    canvas.restoreState()


def cover_page(title, subtitle, audience):
    s = []
    s.append(Spacer(1, 5*cm))
    s.append(Paragraph("BEL KOTDWAR", ParagraphStyle(
        "cb", parent=COVER_BIG, fontSize=14, textColor=SAFFRON, spaceAfter=6)))
    s.append(Paragraph("EXAMINATION PORTAL", COVER_BIG))
    s.append(Spacer(1, 0.5*cm))
    s.append(Paragraph(title, ParagraphStyle(
        "ct", parent=COVER_BIG, fontSize=22, textColor=BLUE, spaceAfter=8)))
    s.append(Paragraph(subtitle, ParagraphStyle(
        "cs", parent=BODY, fontSize=12, textColor=GREY, alignment=TA_CENTER, spaceAfter=24)))
    s.append(Spacer(1, 3*cm))
    s.append(Paragraph(f"Intended audience: <b>{audience}</b>",
                       ParagraphStyle("ca", parent=BODY, alignment=TA_CENTER,
                                      fontSize=11, textColor=NAVY)))
    s.append(Spacer(1, 0.4*cm))
    s.append(Paragraph("Version 1.0  ·  06 May 2026",
                       ParagraphStyle("cv", parent=BODY, alignment=TA_CENTER,
                                      fontSize=10, textColor=GREY)))
    s.append(Spacer(1, 1.2*cm))
    s.append(Paragraph("Owner — Amit Kumar",
                       ParagraphStyle("co", parent=BODY, alignment=TA_CENTER,
                                      fontSize=12, textColor=NAVY,
                                      fontName="Helvetica-Bold")))
    s.append(Paragraph("© 2026 Amit Kumar — All Rights Reserved.  Licensed under MIT.",
                       ParagraphStyle("cc", parent=BODY, alignment=TA_CENTER,
                                      fontSize=9, textColor=GREY)))
    s.append(PageBreak())
    return s


def section(num, name):
    return [Spacer(1, 0.2*cm),
            Paragraph(f"{num}. {name}", H1)]


def step(no, text):
    return Paragraph(f"<b>Step {no}.</b> {text}", BODY)


def bullets(items):
    out = []
    for it in items:
        out.append(Paragraph(it, BULLET, bulletText="•"))
    return out


def screenshot(filename, caption=None, max_w=16, max_h=9):
    out = [Spacer(1, 0.2*cm),
           fitted_image(os.path.join(SHOTS, filename), max_w_cm=max_w, max_h_cm=max_h)]
    if caption:
        out.append(Spacer(1, 0.15*cm))
        out.append(Paragraph(caption, CAPTION))
    return out


# ---------------------------------------------------------------------------
# GUIDE 1 — SUPER ADMIN
# ---------------------------------------------------------------------------
def build_guide_super_admin():
    out = os.path.join(ROOT, "Guide_1_Super_Admin.pdf")
    doc = SimpleDocTemplate(out, pagesize=A4,
                            leftMargin=1.5*cm, rightMargin=1.5*cm,
                            topMargin=2.0*cm, bottomMargin=1.6*cm,
                            title="BEL Kotdwar Exam Portal — Super Admin Guide",
                            author="Amit Kumar")
    flow = []
    flow += cover_page("Super Admin Guide",
                       "Initial setup, account governance, audit & full-system control.",
                       "Super Administrator")

    flow += section("1", "What a Super Admin can do")
    flow += bullets([
        "Sign in with the bootstrapped Super Admin account and re-set the password.",
        "Create / suspend / restore <b>Admin</b> accounts and configure their permissions.",
        "Delegate <b>per-exam access</b> (view / edit / full) to selected admins.",
        "Soft-delete or permanently delete users, exams and questions from <b>Trash</b>.",
        "Inspect a complete <b>activity log</b> of every administrative action.",
        "Override the developer-set verification question for self-edit of own credentials."
    ])

    flow += section("2", "First-time login")
    flow += [step(1, "Open the portal and click <b>Administrator Login</b> on the landing page.")]
    flow += screenshot("01_landing.jpg",
                       "Figure 2.1 — Landing page (click <b>Administrator Login</b>).")
    flow += [step(2, "Enter the seed credentials:")]
    flow += bullets([
        "Email: <b>admin@belkotdwar.in</b>",
        "Password: <b>Admin@123</b>",
    ])
    flow += screenshot("02_admin_login.jpg",
                       "Figure 2.2 — Administrator Login screen.")
    flow += [step(3, "On first login you will land on the Admin Dashboard.  "
                     "Use the sidebar <b>Admin Accounts → Edit (Super Admin row) </b> "
                     "to immediately rotate your password.")]

    flow += [PageBreak()]
    flow += section("3", "Tour of the Admin Dashboard")
    flow += screenshot("03_admin_dashboard.jpg",
                       "Figure 3.1 — Admin dashboard with live counters & active exam windows.")
    flow += bullets([
        "<b>Top stats:</b> total students, exams, live attempts, submissions today.",
        "<b>Active Examination Windows:</b> exams currently within the join window.",
        "<b>Violation Hotspots:</b> top candidates with proctor events.",
        "<b>Currently Writing:</b> live attempts with countdown.",
    ])

    flow += [PageBreak()]
    flow += section("4", "Managing Admins")
    flow += [step(1, "Open <b>Admin Accounts</b> in the sidebar.")]
    flow += screenshot("09_admin_admins.jpg",
                       "Figure 4.1 — Admin account list with permissions and reset action.")
    flow += [step(2, "Click <b>Add Admin</b> to create a new admin account.  Provide name, "
                     "email and a temporary password.  The new admin will land in the table.")]
    flow += [step(3, "Click <b>Permissions</b> to open the matrix dialog and grant / revoke "
                     "rights for: <b>students, exams, questions</b> at action level "
                     "(<i>view, create, edit, delete</i>).  Toggle the global <b>view all "
                     "students</b> / <b>view all exams</b> flags as required.")]
    flow += [step(4, "Use <b>Reset</b> to issue a fresh random password.  The new password "
                     "is displayed once — share it securely with the admin.  Use "
                     "<b>Delete</b> to soft-remove the account.")]

    flow += [PageBreak()]
    flow += section("5", "Trash & Permanent Deletion")
    flow += screenshot("11_admin_trash.jpg",
                       "Figure 5.1 — Trash desk with restore / delete-forever actions.")
    flow += bullets([
        "Trash is the <b>only</b> place where permanent deletion is allowed.",
        "Use the four tabs (Exams / Students / Admins / Questions) to filter records.",
        "<b>Restore Selected</b> reverses the soft-delete; <b>Delete Selected</b> is "
        "irreversible and is fully audit-logged.",
    ])

    flow += [PageBreak()]
    flow += section("6", "Activity Logs")
    flow += screenshot("10_admin_logs.jpg",
                       "Figure 6.1 — Audit trail of every admin action.")
    flow += bullets([
        "Every page view / form submission by any admin is logged with: actor, IP, "
        "user-agent, page, action, and a JSON before/after payload where applicable.",
        "Use the filter bar to narrow by action, admin or date range.",
    ])

    flow += [PageBreak()]
    flow += section("7", "Self-edit of Super Admin credentials")
    flow += [Paragraph(
        "To change your own email or password, you must answer the developer-set "
        "verification question (configured in <code>includes/config.php</code> as "
        "<code>SUPER_VERIFY_QUESTION</code> and <code>SUPER_VERIFY_ANSWER_HASH</code>).  "
        "Only the developer of record can alter the question / hash.", BODY)]
    flow += bullets([
        "Default question: <i>“In which city was BEL Kotdwar unit established?”</i>",
        "Default answer (lowercase, trimmed): <i>kotdwar</i>",
        "To rotate, run "
        "<code>php -r \"echo hash('sha256', strtolower(trim('your-answer')));\"</code> "
        "and paste the value into the constant.",
    ])

    flow += section("8", "Recommended hardening checklist")
    flow += bullets([
        "Rotate the seed password immediately after install.",
        "Configure SMTP (<code>SMTP_HOST</code>, <code>SMTP_USER</code>, "
        "<code>SMTP_PASS</code>) so that credential e-mails work for new students/admins.",
        "Set <code>force_fullscreen=1</code> and a sensible <code>max_violations</code> on each exam.",
        "Remove the <code>debug/</code> folder from production deployments.",
        "Place the application behind HTTPS termination (reverse proxy / ingress).",
        "Schedule a nightly backup of the <code>bel_exam_portal</code> MySQL database.",
    ])

    doc.build(flow, onFirstPage=header_footer, onLaterPages=header_footer)
    print(f"✓ {out}")


# ---------------------------------------------------------------------------
# GUIDE 2 — ADMIN
# ---------------------------------------------------------------------------
def build_guide_admin():
    out = os.path.join(ROOT, "Guide_2_Admin.pdf")
    doc = SimpleDocTemplate(out, pagesize=A4,
                            leftMargin=1.5*cm, rightMargin=1.5*cm,
                            topMargin=2.0*cm, bottomMargin=1.6*cm,
                            title="BEL Kotdwar Exam Portal — Admin Guide",
                            author="Amit Kumar")
    flow = []
    flow += cover_page("Admin Guide",
                       "Day-to-day operations: students, exams, questions, monitoring, results.",
                       "Examination Administrator")

    flow += section("1", "Logging in")
    flow += [step(1, "Open the portal landing page and click <b>Administrator Login</b>.")]
    flow += screenshot("02_admin_login.jpg",
                       "Figure 1.1 — Sign in with your assigned admin email and password.")

    flow += section("2", "Admin Dashboard at a glance")
    flow += screenshot("03_admin_dashboard.jpg",
                       "Figure 2.1 — Counters, active exam windows and violation hotspots.")
    flow += bullets([
        "Top tiles: <b>Students</b> · <b>Exams</b> · <b>Live Attempts</b> · <b>Submitted Today</b>.",
        "<b>Active Examination Windows</b> shows exams open right now.",
        "<b>Recent Average Scores</b> tracks the latest 5 closed exams.",
        "<b>Currently Writing</b> lists candidates whose attempt is in-progress.",
    ])

    flow += [PageBreak()]
    flow += section("3", "Adding & managing students")
    flow += [step(1, "Open <b>Students</b> from the sidebar.")]
    flow += screenshot("04_admin_students.jpg",
                       "Figure 3.1 — Student list with photo, exams assigned and credentials.")
    flow += [step(2, "Click <b>Add Student</b>.  Enter Name, Email, Roll/Staff ID, DOB, "
                     "Category (External / Internal) and (optionally) a candidate photo.  "
                     "Tick the exams to assign.  A 6-character password is auto-generated "
                     "and shown once for you to share.")]
    flow += [step(3, "Use <b>Bulk Upload (CSV)</b> for batch onboarding.  Header format: "
                     "<code>name,email,roll_number,dob,category,password</code>.  "
                     "Per-row exam assignment is supported via the optional "
                     "<code>exam_codes</code> column.")]
    flow += [step(4, "Edit / reset password / email credentials / generate hall-ticket "
                     "directly from each row’s action buttons.")]

    flow += [PageBreak()]
    flow += section("4", "Creating & configuring exams")
    flow += screenshot("05_admin_exams.jpg",
                       "Figure 4.1 — Exam list with code, window, fullscreen and violation caps.")
    flow += [step(1, "Click <b>Create Exam</b>.  Provide name, exam code, duration "
                     "(minutes), join window, max attempts, start/end window, total marks "
                     "and bilingual instructions (EN + HI).")]
    flow += [step(2, "Toggle <b>Fullscreen lockdown</b> and set <b>Max violations</b> "
                     "(default: 5).  Reaching the cap triggers a forced submission.")]

    flow += section("5", "Adding questions")
    flow += [step(1, "From the exam row, click <b>Questions</b>.")]
    flow += screenshot("06_admin_questions.jpg",
                       "Figure 5.1 — Question bank with options & correct-answer flags.")
    flow += bullets([
        "Supported question types: <b>MCQ, multi-select, true/false, short answer, "
        "numeric</b>.",
        "Marks and (optional) negative-marks are stored per question.",
        "Bulk-upload templates for every type are available in <code>bulk_formats/</code>.",
    ])

    flow += [PageBreak()]
    flow += section("6", "Live monitoring of an exam")
    flow += screenshot("07_admin_live_monitor.jpg",
                       "Figure 6.1 — Live monitor with per-exam statistics.")
    flow += [step(1, "Open <b>Live Monitor</b>.  All in-progress + upcoming exams are listed.")]
    flow += [step(2, "Click <b>Open Classroom View</b> to see each candidate’s photo, "
                     "live status (Writing / Done / Absent) and accumulated violation count.")]
    flow += [step(3, "Use the QR-lookup search box to find a single candidate by Roll ID.")]

    flow += [PageBreak()]
    flow += section("7", "Results & exports")
    flow += screenshot("08_admin_results.jpg",
                       "Figure 7.1 — Closed exam results & export.")
    flow += bullets([
        "Filter results by exam name and student.",
        "<b>Export</b> downloads a CSV of all attempts; per-attempt <b>PDF</b> is "
        "available from the action column.",
        "Click any row to drill into question-by-question scoring.",
    ])

    flow += section("8", "Generating Hall Tickets / Admit Cards")
    flow += [step(1, "From the <b>Students</b> list, click <b>Hall Ticket</b> on the "
                     "candidate’s row.  A printable HTML page opens with QR code and photo.")]
    flow += [step(2, "Use the browser’s <b>Print → Save as PDF</b> option to produce the "
                     "downloadable admit card.")]

    flow += section("9", "Tips & limitations")
    flow += bullets([
        "Non-super admins see only the students they created <b>or</b> students "
        "assigned to exams they have been granted access to.",
        "Permanent deletion is a Super-Admin-only action; you can soft-delete via "
        "row’s trash icon (records move to Trash for restore).",
        "If <b>SMTP not configured</b> banner is shown, ask the Super Admin to set "
        "the SMTP block in <code>includes/config.php</code>.",
    ])

    doc.build(flow, onFirstPage=header_footer, onLaterPages=header_footer)
    print(f"✓ {out}")


# ---------------------------------------------------------------------------
# GUIDE 3 — STUDENT
# ---------------------------------------------------------------------------
def build_guide_student():
    out = os.path.join(ROOT, "Guide_3_Student.pdf")
    doc = SimpleDocTemplate(out, pagesize=A4,
                            leftMargin=1.5*cm, rightMargin=1.5*cm,
                            topMargin=2.0*cm, bottomMargin=1.6*cm,
                            title="BEL Kotdwar Exam Portal — Candidate / Student Guide",
                            author="Amit Kumar")
    flow = []
    flow += cover_page("Student / Candidate Guide",
                       "How to log in, take an exam and view your results — step by step.",
                       "Candidate / Student")

    flow += section("1", "Before you begin")
    flow += bullets([
        "Use a desktop or laptop browser (Chrome / Edge / Firefox — latest version).",
        "Allow <b>fullscreen</b> when the exam asks for it.  Leaving fullscreen, "
        "switching tabs or right-clicking is recorded as a violation.",
        "Keep your <b>Hall Ticket</b> handy.  You will need your Roll/Staff ID and DOB.",
        "Stable internet recommended.  Auto-save runs every few seconds.",
    ])

    flow += section("2", "Logging in")
    flow += [step(1, "Open the portal URL provided by your administrator and click "
                     "<b>Candidate / Student Login</b>.")]
    flow += screenshot("01_landing.jpg",
                       "Figure 2.1 — Landing page → click <b>Candidate / Student Login</b>.")
    flow += [step(2, "Enter your <b>Roll Number / Staff ID</b>, <b>Date of Birth</b> and "
                     "<b>Password</b> (received from the BEL administrator).  Click "
                     "<b>Sign In</b>.")]
    flow += screenshot("12_student_login.jpg",
                       "Figure 2.2 — Candidate login screen (Hindi toggle is at the top-right).")
    flow += [step(3, "If your account is already logged-in on another device, the portal "
                     "will ask you to confirm.  Click <b>End old session and login</b>.")]

    flow += [PageBreak()]
    flow += section("3", "Your dashboard")
    flow += screenshot("13_student_dashboard.jpg",
                       "Figure 3.1 — Available examinations grouped by status.")
    flow += bullets([
        "<b>Active</b> exams have a <i>Start Exam</i> button — only enabled inside the join window.",
        "<b>Upcoming</b> exams are visible but cannot be started yet.",
        "<b>Closed</b> exams move automatically to your results history.",
    ])

    flow += section("4", "Reading the instructions")
    flow += screenshot("15_student_instructions.jpg",
                       "Figure 4.1 — Read every panel: verification, environment, browser "
                       "discipline, webcam, navigation, submission and violation policy.")
    flow += [step(1, "Click <b>Start Exam</b> at the bottom of the instructions only when "
                     "you are ready.  The portal will request fullscreen — accept it.")]

    flow += [PageBreak()]
    flow += section("5", "Inside the exam")
    flow += bullets([
        "Use the <b>Question Palette</b> on the right to jump between questions.  "
        "Status colours: green = answered, yellow = marked for review, blue = "
        "answered + marked, grey = not visited.",
        "Click <b>Save & Next</b> to commit an answer (auto-save runs in the background too).",
        "Click <b>Mark for Review</b> to flag a question and revisit later.",
        "The countdown timer at the top right shows time remaining.  When it reaches "
        "zero, the exam is auto-submitted.",
    ])

    flow += section("6", "Violations to avoid")
    flow += bullets([
        "Do not exit fullscreen — press <b>F11</b> to re-enter if you accidentally leave.",
        "Do not switch tabs or windows.  Each switch is logged.",
        "Right-click and clipboard copy/paste are disabled and counted.",
        "After <b>5 violations</b> (default) the exam will be force-submitted.",
    ])

    flow += [PageBreak()]
    flow += section("7", "Submitting & viewing results")
    flow += [step(1, "When done, open the <b>Question Palette</b>, scroll to the bottom and "
                     "click <b>Submit Exam</b>.  Confirm in the dialog box.")]
    flow += [step(2, "After successful submission you will see a confirmation screen, then "
                     "you can click <b>My Results</b> to see your score.")]
    flow += screenshot("14_student_results.jpg",
                       "Figure 7.1 — “My Results” lists every closed exam with score and date.")

    flow += section("8", "Frequently asked questions")
    flow += bullets([
        "<b>I forgot my password.</b>  Passwords are not resettable online — please "
        "contact the BEL Kotdwar examination controller.",
        "<b>The browser refreshed by mistake.</b>  Re-login; the portal will resume "
        "your in-progress attempt and your saved answers will be intact.",
        "<b>I lost internet.</b>  Reconnect quickly; the timer keeps running.  Saved "
        "answers persist on the server.",
        "<b>How do I switch to Hindi?</b>  Click the <b>हिंदी</b> button in the top "
        "bar at any time.",
    ])

    doc.build(flow, onFirstPage=header_footer, onLaterPages=header_footer)
    print(f"✓ {out}")


# ---------------------------------------------------------------------------
# PPTX — All-hands presentation
# ---------------------------------------------------------------------------
def build_pptx():
    out = os.path.join(ROOT, "BEL_Exam_Portal_Presentation.pptx")
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    BLANK = prs.slide_layouts[6]

    NAVY_RGB = RGBColor(0x0E, 0x2A, 0x47)
    SAFFRON_RGB = RGBColor(0xFF, 0x99, 0x33)
    GREEN_RGB = RGBColor(0x13, 0x88, 0x08)
    BLUE_RGB = RGBColor(0x00, 0xA9, 0xE0)
    GREY_RGB = RGBColor(0x47, 0x55, 0x69)
    WHITE_RGB = RGBColor(0xFF, 0xFF, 0xFF)
    LIGHT_RGB = RGBColor(0xF1, 0xF5, 0xF9)

    def add_title_strip(slide, color=NAVY_RGB):
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                     Inches(0), Inches(0),
                                     prs.slide_width, Inches(0.6))
        bar.fill.solid(); bar.fill.fore_color.rgb = color
        bar.line.fill.background()
        # Saffron accent
        accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                        Inches(0), Inches(0.6),
                                        prs.slide_width, Inches(0.05))
        accent.fill.solid(); accent.fill.fore_color.rgb = SAFFRON_RGB
        accent.line.fill.background()

    def add_text(slide, text, left, top, width, height, *,
                 size=18, bold=False, color=NAVY_RGB, align=PP_ALIGN.LEFT,
                 font="Calibri"):
        tb = slide.shapes.add_textbox(left, top, width, height)
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = align
        run = p.add_run()
        run.text = text
        run.font.name = font
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
        return tb

    def add_footer(slide, page):
        add_text(slide, "© 2026 Amit Kumar — BEL Kotdwar Exam Portal",
                 Inches(0.4), Inches(7.05), Inches(8), Inches(0.4),
                 size=10, color=GREY_RGB)
        add_text(slide, f"{page}",
                 Inches(12.4), Inches(7.05), Inches(0.6), Inches(0.4),
                 size=10, color=GREY_RGB, align=PP_ALIGN.RIGHT)

    def add_image(slide, fname, left, top, width, height):
        path = os.path.join(SHOTS, fname)
        if os.path.exists(path):
            slide.shapes.add_picture(path, left, top, width=width, height=height)

    # 1 — Cover slide
    s = prs.slides.add_slide(BLANK)
    bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid(); bg.fill.fore_color.rgb = NAVY_RGB
    bg.line.fill.background()
    add_text(s, "BEL KOTDWAR", Inches(1.0), Inches(2.2), Inches(11), Inches(0.7),
             size=24, color=SAFFRON_RGB, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, "EXAMINATION  PORTAL", Inches(1.0), Inches(2.8), Inches(11), Inches(1.0),
             size=44, color=WHITE_RGB, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, "Secure · Lockdown · Government-grade Online Testing",
             Inches(1.0), Inches(3.9), Inches(11), Inches(0.6),
             size=18, color=BLUE_RGB, align=PP_ALIGN.CENTER)
    # tricolor strip
    for i, c in enumerate([SAFFRON_RGB, WHITE_RGB, GREEN_RGB]):
        bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                 Inches(5.1 + i*1.0), Inches(4.7),
                                 Inches(1.0), Inches(0.18))
        bar.fill.solid(); bar.fill.fore_color.rgb = c
        bar.line.fill.background()
    add_text(s, "Owner — Amit Kumar",
             Inches(1), Inches(5.4), Inches(11), Inches(0.5),
             size=20, color=WHITE_RGB, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, "© 2026 Amit Kumar — All Rights Reserved.  Licensed under MIT.",
             Inches(1), Inches(5.9), Inches(11), Inches(0.4),
             size=12, color=LIGHT_RGB, align=PP_ALIGN.CENTER)
    add_text(s, "Version 1.0  ·  06 May 2026",
             Inches(1), Inches(6.3), Inches(11), Inches(0.4),
             size=12, color=LIGHT_RGB, align=PP_ALIGN.CENTER)

    # 2 — What is the portal
    s = prs.slides.add_slide(BLANK)
    add_title_strip(s)
    add_text(s, "What is the BEL Kotdwar Exam Portal?",
             Inches(0.4), Inches(0.05), Inches(13), Inches(0.55),
             size=24, color=WHITE_RGB, bold=True)
    add_text(s,
             "A self-hosted, browser-based assessment platform for the\n"
             "Kotdwar unit of Bharat Electronics Limited.",
             Inches(0.6), Inches(1.0), Inches(7), Inches(1.5),
             size=18, color=NAVY_RGB)
    bullets_text = ("•  Three roles: Super Admin · Admin · Student\n"
                    "•  Bilingual UI (English / हिंदी)\n"
                    "•  Fullscreen lockdown + tab-switch / blur proctor\n"
                    "•  Auto-save, mark-for-review, instant evaluation\n"
                    "•  Hall ticket / admit card with QR + candidate photo\n"
                    "•  Soft-delete + complete audit trail")
    add_text(s, bullets_text,
             Inches(0.6), Inches(2.6), Inches(7), Inches(4.0),
             size=16, color=GREY_RGB)
    add_image(s, "01_landing.jpg", Inches(7.7), Inches(1.0), Inches(5.3), Inches(3.0))
    add_image(s, "13_student_dashboard.jpg", Inches(7.7), Inches(4.1), Inches(5.3), Inches(3.0))
    add_footer(s, 2)

    # 3 — Architecture
    s = prs.slides.add_slide(BLANK)
    add_title_strip(s)
    add_text(s, "Tech Stack & Architecture",
             Inches(0.4), Inches(0.05), Inches(13), Inches(0.55),
             size=24, color=WHITE_RGB, bold=True)
    arch = ("•  Server  : PHP 8.0+   (no framework — clean PDO + helpers)\n"
            "•  Database: MariaDB / MySQL 5.7+ (utf8mb4, InnoDB)\n"
            "•  Web srv : Apache 2.4 (mod_rewrite) — or `php -S` for dev\n"
            "•  UI      : Bootstrap 5.3.2 + FontAwesome 6.5 (offline)\n"
            "•  Mail    : PHPMailer-style SMTP (optional)\n"
            "•  Reports : HTML → PDF (browser print) + custom QR generator\n"
            "•  Hosting : Any LAMP stack, XAMPP, IIS, or container")
    add_text(s, arch,
             Inches(0.6), Inches(1.0), Inches(7.5), Inches(4.5),
             size=15, color=NAVY_RGB)
    add_text(s,
             "Single repository · zero build step · fully air-gappable\n"
             "(all third-party assets bundled under /assets/lib/).",
             Inches(0.6), Inches(5.6), Inches(7.5), Inches(1),
             size=14, color=GREY_RGB, bold=True)
    add_image(s, "03_admin_dashboard.jpg", Inches(8.3), Inches(1.0), Inches(4.7), Inches(2.7))
    add_image(s, "07_admin_live_monitor.jpg", Inches(8.3), Inches(3.85), Inches(4.7), Inches(2.7))
    add_footer(s, 3)

    # 4 — Super Admin
    s = prs.slides.add_slide(BLANK)
    add_title_strip(s)
    add_text(s, "Role 1 — Super Administrator",
             Inches(0.4), Inches(0.05), Inches(13), Inches(0.55),
             size=24, color=WHITE_RGB, bold=True)
    add_text(s,
             "•  Owns the system: full read/write everywhere\n"
             "•  Creates and configures Admin accounts (per-action permissions)\n"
             "•  Delegates per-exam access (view / edit / full)\n"
             "•  Runs Trash, Activity Logs, and global hardening\n"
             "•  Self-edit gated by developer-set verification question",
             Inches(0.6), Inches(1.0), Inches(6), Inches(4),
             size=16, color=NAVY_RGB)
    add_image(s, "09_admin_admins.jpg", Inches(6.9), Inches(1.0), Inches(6.0), Inches(2.7))
    add_image(s, "10_admin_logs.jpg", Inches(6.9), Inches(3.85), Inches(6.0), Inches(2.7))
    add_footer(s, 4)

    # 5 — Admin
    s = prs.slides.add_slide(BLANK)
    add_title_strip(s)
    add_text(s, "Role 2 — Examination Administrator",
             Inches(0.4), Inches(0.05), Inches(13), Inches(0.55),
             size=24, color=WHITE_RGB, bold=True)
    add_text(s,
             "•  Onboards students individually or via CSV / Excel\n"
             "•  Designs exams (window, duration, marks, instructions, lockdown)\n"
             "•  Builds the question bank — 5 question types, bilingual\n"
             "•  Runs the Live Monitor during exam windows\n"
             "•  Pulls results, exports CSV / PDF, prints hall tickets",
             Inches(0.6), Inches(1.0), Inches(6), Inches(4),
             size=16, color=NAVY_RGB)
    add_image(s, "04_admin_students.jpg", Inches(6.9), Inches(1.0), Inches(6.0), Inches(2.7))
    add_image(s, "06_admin_questions.jpg", Inches(6.9), Inches(3.85), Inches(6.0), Inches(2.7))
    add_footer(s, 5)

    # 6 — Student
    s = prs.slides.add_slide(BLANK)
    add_title_strip(s)
    add_text(s, "Role 3 — Candidate / Student",
             Inches(0.4), Inches(0.05), Inches(13), Inches(0.55),
             size=24, color=WHITE_RGB, bold=True)
    add_text(s,
             "•  Login: Roll/Staff ID + DOB + Password (single active session)\n"
             "•  Dashboard groups exams as Active / Upcoming / Closed\n"
             "•  Pre-exam Instructions + Fullscreen lockdown takeover\n"
             "•  Live question palette, auto-save, mark-for-review\n"
             "•  Instant evaluation; My Results lists every attempt",
             Inches(0.6), Inches(1.0), Inches(6), Inches(4),
             size=16, color=NAVY_RGB)
    add_image(s, "13_student_dashboard.jpg", Inches(6.9), Inches(1.0), Inches(6.0), Inches(2.7))
    add_image(s, "15_student_instructions.jpg", Inches(6.9), Inches(3.85), Inches(6.0), Inches(2.7))
    add_footer(s, 6)

    # 7 — Live Monitor
    s = prs.slides.add_slide(BLANK)
    add_title_strip(s)
    add_text(s, "Live Examination Monitoring",
             Inches(0.4), Inches(0.05), Inches(13), Inches(0.55),
             size=24, color=WHITE_RGB, bold=True)
    add_image(s, "07_admin_live_monitor.jpg",
              Inches(0.6), Inches(1.0), Inches(12.1), Inches(5.5))
    add_footer(s, 7)

    # 8 — Results
    s = prs.slides.add_slide(BLANK)
    add_title_strip(s)
    add_text(s, "Results · Analytics · Exports",
             Inches(0.4), Inches(0.05), Inches(13), Inches(0.55),
             size=24, color=WHITE_RGB, bold=True)
    add_image(s, "08_admin_results.jpg",
              Inches(0.6), Inches(1.0), Inches(7.0), Inches(5.5))
    add_text(s,
             "•  Filter by exam name & student\n"
             "•  Per-attempt PDF (admin/attempt-pdf.php)\n"
             "•  Bulk CSV export for stakeholders\n"
             "•  Drill into question-by-question scoring\n"
             "•  Score distribution available on dashboard",
             Inches(7.9), Inches(1.4), Inches(5.0), Inches(4.5),
             size=15, color=NAVY_RGB)
    add_footer(s, 8)

    # 9 — Security
    s = prs.slides.add_slide(BLANK)
    add_title_strip(s)
    add_text(s, "Security & Proctoring",
             Inches(0.4), Inches(0.05), Inches(13), Inches(0.55),
             size=24, color=WHITE_RGB, bold=True)
    sec = ("•  CSRF tokens on every state-changing form\n"
           "•  BCrypt password hashing (PASSWORD_BCRYPT)\n"
           "•  PDO prepared statements everywhere\n"
           "•  Soft-delete + tamper-evident audit log\n"
           "•  One active session per student (session-table backed)\n"
           "•  Fullscreen, blur, tab-switch, copy-paste detection\n"
           "•  Per-exam violation cap → forced auto-submit\n"
           "•  HTTPS-aware URL helper (X-Forwarded-Proto / Host)\n"
           "•  Offline asset bundle — no third-party CDN calls")
    add_text(s, sec,
             Inches(0.6), Inches(1.0), Inches(7.0), Inches(5.5),
             size=15, color=NAVY_RGB)
    add_image(s, "11_admin_trash.jpg", Inches(7.9), Inches(1.2), Inches(5.1), Inches(2.7))
    add_image(s, "10_admin_logs.jpg", Inches(7.9), Inches(4.0), Inches(5.1), Inches(2.7))
    add_footer(s, 9)

    # 10 — Roadmap
    s = prs.slides.add_slide(BLANK)
    add_title_strip(s)
    add_text(s, "Roadmap & Backlog",
             Inches(0.4), Inches(0.05), Inches(13), Inches(0.55),
             size=24, color=WHITE_RGB, bold=True)
    add_text(s,
             "Already shipped (v1.0)\n"
             "•  All 5 question types · bilingual EN/HI\n"
             "•  Live monitor + classroom export\n"
             "•  Audit log + Trash + per-exam admin grants\n"
             "•  Hall ticket with QR + photo\n",
             Inches(0.6), Inches(1.0), Inches(6), Inches(3),
             size=15, color=GREEN_RGB, bold=True)
    add_text(s,
             "Coming next\n"
             "•  Webcam-based AI proctor (face presence)\n"
             "•  Section-wise timed papers\n"
             "•  Negative-marking analytics dashboard\n"
             "•  Two-factor admin login\n"
             "•  REST API for external SIS integration",
             Inches(0.6), Inches(4.2), Inches(7), Inches(3),
             size=15, color=NAVY_RGB)
    add_image(s, "05_admin_exams.jpg", Inches(7.5), Inches(1.5), Inches(5.5), Inches(5.0))
    add_footer(s, 10)

    # 11 — Deployment
    s = prs.slides.add_slide(BLANK)
    add_title_strip(s)
    add_text(s, "Deployment in 60 seconds",
             Inches(0.4), Inches(0.05), Inches(13), Inches(0.55),
             size=24, color=WHITE_RGB, bold=True)
    deploy = (
        "1. Install XAMPP (or LAMP)\n"
        "2. Drop the bel_exam_portal/ folder into htdocs/\n"
        "3. Import schema.sql via phpMyAdmin\n"
        "   (optionally also sample_data.sql for demo content)\n"
        "4. Browse to http://localhost/bel_exam_portal/\n"
        "5. Sign in: admin@belkotdwar.in / Admin@123\n"
        "6. Rotate the seed password immediately"
    )
    add_text(s, deploy,
             Inches(0.6), Inches(1.0), Inches(8), Inches(5),
             size=18, color=NAVY_RGB, font="Consolas")
    add_image(s, "02_admin_login.jpg",
              Inches(8.5), Inches(1.5), Inches(4.5), Inches(4.5))
    add_footer(s, 11)

    # 12 — Closing
    s = prs.slides.add_slide(BLANK)
    bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid(); bg.fill.fore_color.rgb = NAVY_RGB
    bg.line.fill.background()
    add_text(s, "Thank You",
             Inches(0), Inches(2.4), prs.slide_width, Inches(1.4),
             size=66, color=WHITE_RGB, bold=True, align=PP_ALIGN.CENTER)
    add_text(s,
             "Built with ❤  for BEL Kotdwar by Amit Kumar.",
             Inches(0), Inches(4.0), prs.slide_width, Inches(0.6),
             size=20, color=BLUE_RGB, align=PP_ALIGN.CENTER)
    add_text(s,
             "© 2026 Amit Kumar — All Rights Reserved.   Licensed under MIT.",
             Inches(0), Inches(4.7), prs.slide_width, Inches(0.5),
             size=14, color=LIGHT_RGB, align=PP_ALIGN.CENTER)
    add_text(s,
             "github.com/amit-kumar84/bel_exam_portal_1.0",
             Inches(0), Inches(5.3), prs.slide_width, Inches(0.5),
             size=14, color=SAFFRON_RGB, align=PP_ALIGN.CENTER)

    prs.save(out)
    print(f"✓ {out}")


if __name__ == "__main__":
    build_guide_super_admin()
    build_guide_admin()
    build_guide_student()
    build_pptx()
    print("\nAll documents generated in:", ROOT)
