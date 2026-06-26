-- ========================================================
--  EduGuard AI — Students Table (Stream-Based Subjects)
--  Gadisa Bekele | Rift Valley University | 2025/2026
-- ========================================================
--  Subject structure (Ethiopian Grade 11-12 streams):
--    Common:          Mathematics, English
--    Natural Science:  Physics, Chemistry, Biology
--    Social Science:   Economics, History, Geography
-- ========================================================
--  HOW TO USE:
--  1. Open phpMyAdmin → eduguard database
--  2. Click "SQL" tab
--  3. Paste this entire file → Click "Go"
--     (If the old "students" table already exists with the
--      OLD columns, this will drop and recreate it cleanly.)
-- ========================================================

USE eduguard;

DROP TABLE IF EXISTS students;

CREATE TABLE students (
    id                   INT AUTO_INCREMENT PRIMARY KEY,
    student_id           VARCHAR(20)  UNIQUE NOT NULL,
    school               VARCHAR(150) NOT NULL,
    grade                VARCHAR(20)  NOT NULL,
    stream               VARCHAR(20)  NOT NULL COMMENT 'Natural Science or Social Science',
    gender               VARCHAR(10)  NOT NULL,
    age                  INT          NOT NULL,
    region               VARCHAR(50)  NOT NULL,

    -- Common subjects (all students)
    math_score           FLOAT        NOT NULL,
    english_score        FLOAT        NOT NULL,

    -- Natural Science stream subjects (NULL for Social Science students)
    physics_score        FLOAT        NULL,
    chemistry_score      FLOAT        NULL,
    biology_score        FLOAT        NULL,

    -- Social Science stream subjects (NULL for Natural Science students)
    economics_score      FLOAT        NULL,
    history_score        FLOAT        NULL,
    geography_score      FLOAT        NULL,

    average_score        FLOAT        NOT NULL,
    attendance_pct       FLOAT        NOT NULL,
    study_hours_per_day  FLOAT        NOT NULL,
    disciplinary_actions INT          NOT NULL,
    extracurricular      VARCHAR(5)   NOT NULL,
    previous_failures    INT          NOT NULL,
    teacher_support      INT          NOT NULL,
    parent_education     VARCHAR(30)  NOT NULL,
    family_income        VARCHAR(20)  NOT NULL,
    internet_access      VARCHAR(5)   NOT NULL,
    distance_km          FLOAT        NOT NULL,
    at_risk              TINYINT(1)   NOT NULL COMMENT '1=At-Risk, 0=Not At-Risk',
    created_at           DATETIME     DEFAULT CURRENT_TIMESTAMP,

    INDEX idx_school (school),
    INDEX idx_grade (grade),
    INDEX idx_stream (stream),
    INDEX idx_at_risk (at_risk)
);

-- ========================================================
-- Table created! Now run import_to_database.py to fill it
-- with the 20,000 generated student records.
-- ========================================================
