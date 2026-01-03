import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'skillsync.settings')
django.setup()

from django.contrib.auth.models import User
from core.models import *

def populate_data():
    """Populate database with sample data"""
    
    print("Creating sample data...")
    
    # Create admin user
    admin_user, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'first_name': 'Admin',
            'last_name': 'User',
            'email': 'admin@skillsync.com',
            'is_staff': True,
            'is_superuser': True
        }
    )
    if created:
        admin_user.set_password('admin123')
        admin_user.save()
        admin_user.userprofile.role = 'admin'
        admin_user.userprofile.save()
        print("Admin user created")
    
    # Create sample student
    student_user, created = User.objects.get_or_create(
        username='student',
        defaults={
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'student@skillsync.com'
        }
    )
    if created:
        student_user.set_password('student123')
        student_user.save()
        print("Student user created")
    
    # Create Skills
    skills_data = [
        ('Python', 'Python programming language', 'technical'),
        ('JavaScript', 'JavaScript programming language', 'technical'),
        ('React', 'React.js frontend framework', 'technical'),
        ('Django', 'Django web framework', 'technical'),
        ('SQL', 'Structured Query Language', 'technical'),
        ('HTML/CSS', 'Web markup and styling', 'technical'),
        ('Git', 'Version control system', 'technical'),
        ('Communication', 'Effective communication skills', 'soft'),
        ('Leadership', 'Leadership and management skills', 'soft'),
        ('Problem Solving', 'Analytical and problem-solving skills', 'soft'),
        ('Teamwork', 'Collaboration and teamwork', 'soft'),
        ('Time Management', 'Efficient time management', 'soft'),
    ]
    
    for name, description, category in skills_data:
        skill, created = Skill.objects.get_or_create(
            name=name,
            defaults={'description': description, 'category': category}
        )
        if created:
            print(f"Created skill: {name}")
    
    # Create Job Roles
    job_roles_data = [
        ('Full Stack Developer', 'Develop both frontend and backend applications using modern technologies', 'mid'),
        ('Frontend Developer', 'Create user interfaces and client-side applications', 'entry'),
        ('Backend Developer', 'Develop server-side applications and APIs', 'entry'),
        ('Python Developer', 'Develop applications using Python and related frameworks', 'entry'),
        ('Team Lead', 'Lead development teams and manage projects', 'senior'),
    ]
    
    for title, description, level in job_roles_data:
        job_role, created = JobRole.objects.get_or_create(
            title=title,
            defaults={'description': description, 'experience_level': level}
        )
        if created:
            print(f"Created job role: {title}")
    
    # Create Job Role Skills
    job_role_skills = [
        ('Full Stack Developer', ['Python', 'JavaScript', 'React', 'Django', 'SQL', 'HTML/CSS', 'Git']),
        ('Frontend Developer', ['JavaScript', 'React', 'HTML/CSS', 'Git']),
        ('Backend Developer', ['Python', 'Django', 'SQL', 'Git']),
        ('Python Developer', ['Python', 'Django', 'SQL', 'Git']),
        ('Team Lead', ['Leadership', 'Communication', 'Problem Solving', 'Time Management']),
    ]
    
    for job_title, skill_names in job_role_skills:
        job_role = JobRole.objects.get(title=job_title)
        for skill_name in skill_names:
            skill = Skill.objects.get(name=skill_name)
            job_role_skill, created = JobRoleSkill.objects.get_or_create(
                job_role=job_role,
                skill=skill,
                defaults={'required_level': 'intermediate' if skill.category == 'technical' else 'beginner'}
            )
            if created:
                print(f"Added {skill_name} to {job_title}")
    
    # Create Sample Assessments
    python_skill = Skill.objects.get(name='Python')
    assessment, created = Assessment.objects.get_or_create(
        skill=python_skill,
        title='Python Fundamentals Assessment',
        defaults={
            'description': 'Test your basic Python programming knowledge',
            'difficulty_level': 'beginner',
            'time_limit': 30,
            'passing_score': 70
        }
    )
    
    if created:
        print("Created Python assessment")
        
        # Create sample questions
        questions_data = [
            {
                'question_text': 'What is the correct way to create a list in Python?',
                'option_a': 'list = []',
                'option_b': 'list = ()',
                'option_c': 'list = {}',
                'option_d': 'list = ""',
                'correct_answer': 'A',
                'explanation': 'Square brackets [] are used to create lists in Python.'
            },
            {
                'question_text': 'Which of the following is used to define a function in Python?',
                'option_a': 'function',
                'option_b': 'def',
                'option_c': 'define',
                'option_d': 'func',
                'correct_answer': 'B',
                'explanation': 'The "def" keyword is used to define functions in Python.'
            },
            {
                'question_text': 'What is the output of print(type([]))?',
                'option_a': '<class "list">',
                'option_b': '<class "array">',
                'option_c': '<class "tuple">',
                'option_d': '<class "dict">',
                'correct_answer': 'A',
                'explanation': 'The type() function returns the class type, and [] creates a list.'
            },
        ]
        
        for q_data in questions_data:
            Question.objects.create(assessment=assessment, **q_data)
            print(f"Created question: {q_data['question_text'][:30]}...")
    
    # Add some skills to student user
    student_skills = [
        ('Python', 'intermediate'),
        ('JavaScript', 'beginner'),
        ('Communication', 'advanced'),
        ('Problem Solving', 'intermediate'),
    ]
    
    for skill_name, level in student_skills:
        skill = Skill.objects.get(name=skill_name)
        user_skill, created = UserSkill.objects.get_or_create(
            user=student_user,
            skill=skill,
            defaults={'proficiency_level': level}
        )
        if created:
            print(f"Added {skill_name} ({level}) to student")
            
            # Create progress entry
            UserProgress.objects.get_or_create(
                user=student_user,
                skill=skill,
                defaults={
                    'status': 'in_progress' if level != 'advanced' else 'completed',
                    'progress_percentage': 50 if level == 'beginner' else 75 if level == 'intermediate' else 100
                }
            )
    
    print("\nSample data population completed!")
    print("\nLogin credentials:")
    print("Admin: username='admin', password='admin123'")
    print("Student: username='student', password='student123'")

if __name__ == '__main__':
    populate_data()