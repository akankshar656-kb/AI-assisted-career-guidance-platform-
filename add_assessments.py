import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'skillsync.settings')
django.setup()

from core.models import *

# Create JavaScript Assessment
js_skill = Skill.objects.get(name='JavaScript')
js_assessment, created = Assessment.objects.get_or_create(
    skill=js_skill,
    title='JavaScript Fundamentals Assessment',
    defaults={
        'description': 'Test your JavaScript programming knowledge',
        'difficulty_level': 'beginner',
        'time_limit': 25,
        'passing_score': 70
    }
)

if created:
    # JavaScript questions
    js_questions = [
        {
            'question_text': 'Which of the following is used to declare a variable in JavaScript?',
            'option_a': 'var',
            'option_b': 'variable',
            'option_c': 'v',
            'option_d': 'declare',
            'correct_answer': 'A',
            'explanation': 'The "var" keyword is used to declare variables in JavaScript.'
        },
        {
            'question_text': 'What does "=== " operator do in JavaScript?',
            'option_a': 'Assignment',
            'option_b': 'Equality check',
            'option_c': 'Strict equality check',
            'option_d': 'Not equal',
            'correct_answer': 'C',
            'explanation': 'The "===" operator checks for strict equality (value and type).'
        }
    ]
    
    for q_data in js_questions:
        Question.objects.create(assessment=js_assessment, **q_data)
    print("JavaScript assessment created")

# Create React Assessment
react_skill = Skill.objects.get(name='React')
react_assessment, created = Assessment.objects.get_or_create(
    skill=react_skill,
    title='React Basics Assessment',
    defaults={
        'description': 'Test your React.js knowledge',
        'difficulty_level': 'intermediate',
        'time_limit': 30,
        'passing_score': 75
    }
)

if created:
    react_questions = [
        {
            'question_text': 'What is JSX in React?',
            'option_a': 'JavaScript XML',
            'option_b': 'Java Syntax Extension',
            'option_c': 'JSON Extension',
            'option_d': 'JavaScript Extension',
            'correct_answer': 'A',
            'explanation': 'JSX stands for JavaScript XML and allows writing HTML in React.'
        }
    ]
    
    for q_data in react_questions:
        Question.objects.create(assessment=react_assessment, **q_data)
    print("React assessment created")

# Create Communication Assessment
comm_skill = Skill.objects.get(name='Communication')
comm_assessment, created = Assessment.objects.get_or_create(
    skill=comm_skill,
    title='Communication Skills Assessment',
    defaults={
        'description': 'Test your communication abilities',
        'difficulty_level': 'beginner',
        'time_limit': 20,
        'passing_score': 70
    }
)

if created:
    comm_questions = [
        {
            'question_text': 'What is active listening?',
            'option_a': 'Listening to music',
            'option_b': 'Fully concentrating and responding to the speaker',
            'option_c': 'Listening while doing other tasks',
            'option_d': 'Hearing without paying attention',
            'correct_answer': 'B',
            'explanation': 'Active listening involves full attention and engagement with the speaker.'
        }
    ]
    
    for q_data in comm_questions:
        Question.objects.create(assessment=comm_assessment, **q_data)
    print("Communication assessment created")

print("All assessments created successfully!")