-- SkillSync Database Schema - Raw SQL Queries

-- Create Database
CREATE DATABASE skillsync_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE skillsync_db;

-- Skills Table
CREATE TABLE core_skill (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    description TEXT,
    category VARCHAR(50) DEFAULT 'technical',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_skill_name (name),
    INDEX idx_skill_category (category)
);

-- Job Roles Table
CREATE TABLE core_jobrole (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    description TEXT NOT NULL,
    experience_level VARCHAR(20) DEFAULT 'entry',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_jobrole_title (title),
    INDEX idx_jobrole_level (experience_level)
);

-- Job Role Skills (Many-to-Many with additional fields)
CREATE TABLE core_jobroleskill (
    id INT AUTO_INCREMENT PRIMARY KEY,
    job_role_id INT NOT NULL,
    skill_id INT NOT NULL,
    required_level VARCHAR(20) DEFAULT 'beginner',
    FOREIGN KEY (job_role_id) REFERENCES core_jobrole(id) ON DELETE CASCADE,
    FOREIGN KEY (skill_id) REFERENCES core_skill(id) ON DELETE CASCADE,
    UNIQUE KEY unique_jobrole_skill (job_role_id, skill_id),
    INDEX idx_jobroleskill_jobrole (job_role_id),
    INDEX idx_jobroleskill_skill (skill_id)
);

-- User Skills Table
CREATE TABLE core_userskill (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    skill_id INT NOT NULL,
    proficiency_level VARCHAR(20) DEFAULT 'beginner',
    self_assessed BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES auth_user(id) ON DELETE CASCADE,
    FOREIGN KEY (skill_id) REFERENCES core_skill(id) ON DELETE CASCADE,
    UNIQUE KEY unique_user_skill (user_id, skill_id),
    INDEX idx_userskill_user (user_id),
    INDEX idx_userskill_skill (skill_id),
    INDEX idx_userskill_level (proficiency_level)
);

-- Assessments Table
CREATE TABLE core_assessment (
    id INT AUTO_INCREMENT PRIMARY KEY,
    skill_id INT NOT NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    difficulty_level VARCHAR(20) DEFAULT 'beginner',
    time_limit INT DEFAULT 30,
    passing_score INT DEFAULT 70,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (skill_id) REFERENCES core_skill(id) ON DELETE CASCADE,
    INDEX idx_assessment_skill (skill_id),
    INDEX idx_assessment_difficulty (difficulty_level),
    INDEX idx_assessment_active (is_active)
);

-- Questions Table
CREATE TABLE core_question (
    id INT AUTO_INCREMENT PRIMARY KEY,
    assessment_id INT NOT NULL,
    question_text TEXT NOT NULL,
    option_a VARCHAR(200) NOT NULL,
    option_b VARCHAR(200) NOT NULL,
    option_c VARCHAR(200) NOT NULL,
    option_d VARCHAR(200) NOT NULL,
    correct_answer CHAR(1) NOT NULL,
    explanation TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (assessment_id) REFERENCES core_assessment(id) ON DELETE CASCADE,
    INDEX idx_question_assessment (assessment_id)
);

-- Test Results Table
CREATE TABLE core_testresult (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    assessment_id INT NOT NULL,
    score INT NOT NULL,
    total_questions INT NOT NULL,
    correct_answers INT NOT NULL,
    time_taken INT NOT NULL,
    passed BOOLEAN NOT NULL,
    completed_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES auth_user(id) ON DELETE CASCADE,
    FOREIGN KEY (assessment_id) REFERENCES core_assessment(id) ON DELETE CASCADE,
    INDEX idx_testresult_user (user_id),
    INDEX idx_testresult_assessment (assessment_id),
    INDEX idx_testresult_completed (completed_at),
    INDEX idx_testresult_score (score)
);

-- User Progress Table
CREATE TABLE core_userprogress (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    skill_id INT NOT NULL,
    status VARCHAR(20) DEFAULT 'not_started',
    progress_percentage INT DEFAULT 0,
    last_activity DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES auth_user(id) ON DELETE CASCADE,
    FOREIGN KEY (skill_id) REFERENCES core_skill(id) ON DELETE CASCADE,
    UNIQUE KEY unique_user_progress (user_id, skill_id),
    INDEX idx_userprogress_user (user_id),
    INDEX idx_userprogress_skill (skill_id),
    INDEX idx_userprogress_status (status)
);

-- User Profile Table
CREATE TABLE core_userprofile (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT UNIQUE NOT NULL,
    role VARCHAR(20) DEFAULT 'student',
    bio TEXT,
    phone VARCHAR(15),
    linkedin_url VARCHAR(200),
    github_url VARCHAR(200),
    resume VARCHAR(100),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES auth_user(id) ON DELETE CASCADE,
    INDEX idx_userprofile_role (role)
);

-- Sample Data Insertion Queries

-- Insert Skills
INSERT INTO core_skill (name, description, category) VALUES
('Python', 'Python programming language', 'technical'),
('JavaScript', 'JavaScript programming language', 'technical'),
('React', 'React.js framework', 'technical'),
('Django', 'Django web framework', 'technical'),
('SQL', 'Structured Query Language', 'technical'),
('Communication', 'Effective communication skills', 'soft'),
('Leadership', 'Leadership and management skills', 'soft'),
('Problem Solving', 'Analytical and problem-solving skills', 'soft');

-- Insert Job Roles
INSERT INTO core_jobrole (title, description, experience_level) VALUES
('Full Stack Developer', 'Develop both frontend and backend applications', 'mid'),
('Frontend Developer', 'Develop user interfaces and client-side applications', 'entry'),
('Backend Developer', 'Develop server-side applications and APIs', 'entry'),
('Team Lead', 'Lead development teams and manage projects', 'senior');

-- Complex Queries for Analytics

-- Get user skill proficiency summary
SELECT 
    u.username,
    s.name as skill_name,
    us.proficiency_level,
    us.created_at
FROM auth_user u
JOIN core_userskill us ON u.id = us.user_id
JOIN core_skill s ON us.skill_id = s.id
ORDER BY u.username, s.name;

-- Job role matching query
SELECT 
    jr.title as job_role,
    s.name as required_skill,
    jrs.required_level,
    CASE 
        WHEN us.proficiency_level IS NOT NULL THEN us.proficiency_level
        ELSE 'Not Acquired'
    END as user_level,
    CASE 
        WHEN us.proficiency_level >= jrs.required_level THEN 'Match'
        ELSE 'Gap'
    END as status
FROM core_jobrole jr
JOIN core_jobroleskill jrs ON jr.id = jrs.job_role_id
JOIN core_skill s ON jrs.skill_id = s.id
LEFT JOIN core_userskill us ON s.id = us.skill_id AND us.user_id = 1  -- Replace 1 with actual user_id
ORDER BY jr.title, s.name;

-- User readiness percentage for job roles
SELECT 
    jr.title as job_role,
    COUNT(jrs.skill_id) as total_required_skills,
    COUNT(us.skill_id) as matched_skills,
    ROUND((COUNT(us.skill_id) * 100.0 / COUNT(jrs.skill_id)), 2) as readiness_percentage
FROM core_jobrole jr
JOIN core_jobroleskill jrs ON jr.id = jrs.job_role_id
LEFT JOIN core_userskill us ON jrs.skill_id = us.skill_id 
    AND us.user_id = 1  -- Replace with actual user_id
    AND us.proficiency_level >= jrs.required_level
GROUP BY jr.id, jr.title
ORDER BY readiness_percentage DESC;

-- Assessment performance analytics
SELECT 
    s.name as skill_name,
    a.title as assessment_title,
    COUNT(tr.id) as total_attempts,
    AVG(tr.score) as average_score,
    COUNT(CASE WHEN tr.passed = 1 THEN 1 END) as passed_count,
    ROUND((COUNT(CASE WHEN tr.passed = 1 THEN 1 END) * 100.0 / COUNT(tr.id)), 2) as pass_rate
FROM core_skill s
JOIN core_assessment a ON s.id = a.skill_id
JOIN core_testresult tr ON a.id = tr.assessment_id
GROUP BY s.id, a.id
ORDER BY s.name, a.title;

-- User progress tracking
SELECT 
    u.username,
    s.name as skill_name,
    up.status,
    up.progress_percentage,
    up.last_activity
FROM auth_user u
JOIN core_userprogress up ON u.id = up.user_id
JOIN core_skill s ON up.skill_id = s.id
WHERE up.status != 'not_started'
ORDER BY u.username, up.last_activity DESC;