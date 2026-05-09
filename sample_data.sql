-- Sample data for BEL Kotdwar Exam Portal demo / documentation
USE bel_exam_portal;

-- ===== Additional admins =====
-- Password for ALL seed admins: Admin@123 (same bcrypt hash as super admin)
INSERT INTO users (role, name, email, password_hash, is_super, created_by) VALUES
  ('admin', 'Rajesh Sharma',  'rajesh.sharma@belkotdwar.in', '$2y$10$p.sgOKAPyNNepDIq8LSTsuAsfyhwdjE4n9RrEMO0NfWAm.RkGKxQ6', 0, 1),
  ('admin', 'Priya Verma',    'priya.verma@belkotdwar.in',   '$2y$10$p.sgOKAPyNNepDIq8LSTsuAsfyhwdjE4n9RrEMO0NfWAm.RkGKxQ6', 0, 1);

-- ===== Sample students =====
-- Plain password = "stud01" (bcrypt hash precomputed below)
-- Hash for "stud01":
SET @stud_hash := '$2y$10$3SXi.QzFw4aQ7YmuIieFSurbGsWYbXLgLND8vuLQ42icnIClZ/Z5m';

INSERT INTO users (role, name, email, password_hash, plain_password, roll_number, dob, category, created_by) VALUES
  ('student', 'Amit Kumar',     'amit.kumar@candidate.in',    @stud_hash, 'stud01', 'BEL-KOT-001', '1998-03-15', 'external', 1),
  ('student', 'Neha Singh',     'neha.singh@candidate.in',    @stud_hash, 'stud01', 'BEL-KOT-002', '2000-07-22', 'external', 1),
  ('student', 'Rohit Yadav',    'rohit.yadav@candidate.in',   @stud_hash, 'stud01', 'BEL-KOT-003', '1999-11-09', 'internal', 1),
  ('student', 'Suman Tiwari',   'suman.tiwari@candidate.in',  @stud_hash, 'stud01', 'BEL-KOT-004', '2001-01-18', 'external', 1),
  ('student', 'Vikram Patel',   'vikram.patel@candidate.in',  @stud_hash, 'stud01', 'BEL-KOT-005', '1997-09-30', 'internal', 1);

-- ===== Sample exams =====
INSERT INTO exams (exam_name, exam_code, duration_minutes, join_window_minutes, max_attempts,
                   start_time, end_time, total_marks, instructions, force_fullscreen, max_violations, created_by)
VALUES
  ('Junior Engineer (Electronics) — Recruitment 2026',
   'BEL-JE-2026',
   60, 15, 1,
   DATE_ADD(NOW(), INTERVAL -1 DAY), DATE_ADD(NOW(), INTERVAL 30 DAY),
   100,
   'Read all questions carefully. Negative marking applies for wrong answers in MCQ section.',
   1, 5, 1),
  ('Cyber Security Awareness Test',
   'BEL-CYB-2026',
   30, 5, 1,
   DATE_ADD(NOW(), INTERVAL -7 DAY), DATE_ADD(NOW(), INTERVAL 60 DAY),
   50,
   'All questions are mandatory. Stay in fullscreen at all times.',
   1, 3, 1),
  ('Internal Promotion Examination — Grade-II',
   'BEL-IPE-2026',
   90, 10, 1,
   DATE_ADD(NOW(), INTERVAL 7 DAY), DATE_ADD(NOW(), INTERVAL 14 DAY),
   150,
   'Promotion exam for internal staff.',
   1, 5, 1);

-- ===== Sample questions for Exam 1 (BEL-JE-2026) =====
SET @e1 := (SELECT id FROM exams WHERE exam_code='BEL-JE-2026');

INSERT INTO questions (exam_id, question_type, question_text, marks, negative_marks) VALUES
  (@e1, 'mcq', 'Which device converts AC to DC?', 2, 0.5),
  (@e1, 'mcq', 'The unit of electrical resistance is?', 2, 0.5),
  (@e1, 'mcq', 'Which gate is known as a universal gate?', 2, 0.5),
  (@e1, 'true_false', 'Ohm''s law applies only to linear resistors.', 1, 0),
  (@e1, 'mcq', 'A diode primarily allows current to flow in?', 2, 0.5);

-- Options for MCQs
SET @q1 := (SELECT id FROM questions WHERE exam_id=@e1 AND question_text LIKE 'Which device converts AC%' LIMIT 1);
INSERT INTO question_options (question_id, opt_order, opt_text, is_correct) VALUES
  (@q1, 1, 'Transformer', 0), (@q1, 2, 'Rectifier', 1),
  (@q1, 3, 'Inverter', 0),    (@q1, 4, 'Oscillator', 0);

SET @q2 := (SELECT id FROM questions WHERE exam_id=@e1 AND question_text LIKE 'The unit of electrical resistance%' LIMIT 1);
INSERT INTO question_options (question_id, opt_order, opt_text, is_correct) VALUES
  (@q2, 1, 'Volt', 0),  (@q2, 2, 'Ampere', 0),
  (@q2, 3, 'Ohm', 1),   (@q2, 4, 'Watt', 0);

SET @q3 := (SELECT id FROM questions WHERE exam_id=@e1 AND question_text LIKE 'Which gate is known as a universal gate%' LIMIT 1);
INSERT INTO question_options (question_id, opt_order, opt_text, is_correct) VALUES
  (@q3, 1, 'AND', 0),   (@q3, 2, 'OR', 0),
  (@q3, 3, 'NAND', 1),  (@q3, 4, 'XOR', 0);

SET @q5 := (SELECT id FROM questions WHERE exam_id=@e1 AND question_text LIKE 'A diode primarily allows%' LIMIT 1);
INSERT INTO question_options (question_id, opt_order, opt_text, is_correct) VALUES
  (@q5, 1, 'One direction',  1), (@q5, 2, 'Both directions', 0),
  (@q5, 3, 'Neither',        0), (@q5, 4, 'Sideways',        0);

UPDATE questions SET correct_bool=1 WHERE exam_id=@e1 AND question_type='true_false';

-- ===== Sample questions for Cyber Security exam =====
SET @e2 := (SELECT id FROM exams WHERE exam_code='BEL-CYB-2026');
INSERT INTO questions (exam_id, question_type, question_text, marks, negative_marks) VALUES
  (@e2, 'mcq', 'Phishing attacks usually arrive via?', 2, 0),
  (@e2, 'mcq', 'A strong password should contain?', 2, 0),
  (@e2, 'true_false', 'You should share your OTP with bank staff.', 1, 0);

SET @q21 := (SELECT id FROM questions WHERE exam_id=@e2 AND question_text LIKE 'Phishing%' LIMIT 1);
INSERT INTO question_options (question_id, opt_order, opt_text, is_correct) VALUES
  (@q21, 1, 'Postal mail', 0), (@q21, 2, 'Email/SMS', 1),
  (@q21, 3, 'Fax',         0), (@q21, 4, 'Telegram',  0);

SET @q22 := (SELECT id FROM questions WHERE exam_id=@e2 AND question_text LIKE 'A strong password%' LIMIT 1);
INSERT INTO question_options (question_id, opt_order, opt_text, is_correct) VALUES
  (@q22, 1, 'Only lowercase letters',                                    0),
  (@q22, 2, 'Only your name',                                            0),
  (@q22, 3, 'Mix of upper/lower case, numbers and symbols (12+ chars)',  1),
  (@q22, 4, '"password123"',                                             0);

UPDATE questions SET correct_bool=0 WHERE exam_id=@e2 AND question_type='true_false';

-- ===== Exam assignments =====
INSERT INTO exam_assignments (user_id, exam_id)
SELECT u.id, @e1 FROM users u WHERE u.role='student';

INSERT INTO exam_assignments (user_id, exam_id)
SELECT u.id, @e2 FROM users u WHERE u.role='student' AND u.roll_number IN ('BEL-KOT-001','BEL-KOT-002','BEL-KOT-003');

-- ===== A couple of submitted attempts for nice analytics screenshots =====
INSERT INTO attempts (user_id, exam_id, attempt_no, started_at, ends_at, submitted_at, status, score, total)
SELECT u.id, @e2, 1,
  DATE_ADD(NOW(), INTERVAL -1 DAY),
  DATE_ADD(NOW(), INTERVAL -1 DAY) + INTERVAL 30 MINUTE,
  DATE_ADD(NOW(), INTERVAL -1 DAY) + INTERVAL 22 MINUTE,
  'submitted', 4.0, 5.0
FROM users u WHERE u.roll_number='BEL-KOT-001';

INSERT INTO attempts (user_id, exam_id, attempt_no, started_at, ends_at, submitted_at, status, score, total)
SELECT u.id, @e2, 1,
  DATE_ADD(NOW(), INTERVAL -2 DAY),
  DATE_ADD(NOW(), INTERVAL -2 DAY) + INTERVAL 30 MINUTE,
  DATE_ADD(NOW(), INTERVAL -2 DAY) + INTERVAL 18 MINUTE,
  'submitted', 5.0, 5.0
FROM users u WHERE u.roll_number='BEL-KOT-002';

-- A live in-progress attempt
INSERT INTO attempts (user_id, exam_id, attempt_no, started_at, ends_at, status)
SELECT u.id, @e1, 1,
  NOW(), DATE_ADD(NOW(), INTERVAL 1 HOUR), 'in_progress'
FROM users u WHERE u.roll_number='BEL-KOT-003';

-- One sample violation for hotspots panel
INSERT INTO violations (attempt_id, user_id, event_type, description, event_time)
SELECT a.id, a.user_id, 'tab_switch', 'Window/tab switch detected', NOW()
FROM attempts a JOIN users u ON u.id=a.user_id
WHERE u.roll_number='BEL-KOT-003' AND a.status='in_progress' LIMIT 1;
