from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Count, Avg, Q
from django.http import JsonResponse
from django.utils import timezone
from django.core.paginator import Paginator
from .models import *
from .forms import *

def is_admin(user):
    """Check if user is admin"""
    return user.is_authenticated and hasattr(user, 'userprofile') and user.userprofile.role == 'admin'

def home(request):
    """Home page"""
    skills_count = Skill.objects.count()
    job_roles_count = JobRole.objects.count()
    users_count = User.objects.filter(userprofile__role='student').count()
    
    context = {
        'skills_count': skills_count,
        'job_roles_count': job_roles_count,
        'users_count': users_count,
    }
    return render(request, 'core/home.html', context)

def register(request):
    """User registration"""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # UserProfile is automatically created by signal
            # Set role to student
            user.userprofile.role = 'student'
            user.userprofile.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def dashboard(request):
    """User dashboard"""
    user = request.user
    
    # Get user skills
    user_skills = UserSkill.objects.filter(user=user).select_related('skill')
    
    # Get user progress
    user_progress = UserProgress.objects.filter(user=user).select_related('skill')
    
    # Get recent test results
    recent_tests = TestResult.objects.filter(user=user).select_related('assessment__skill')[:5]
    
    # Calculate job readiness
    job_roles = JobRole.objects.all()
    job_readiness = []
    
    for job_role in job_roles:
        required_skills = JobRoleSkill.objects.filter(job_role=job_role)
        total_required = required_skills.count()
        
        if total_required > 0:
            matched_skills = 0
            for req_skill in required_skills:
                user_skill = user_skills.filter(skill=req_skill.skill).first()
                if user_skill and user_skill.proficiency_level >= req_skill.required_level:
                    matched_skills += 1
            
            readiness_percentage = (matched_skills / total_required) * 100
            job_readiness.append({
                'job_role': job_role,
                'readiness_percentage': round(readiness_percentage, 1),
                'matched_skills': matched_skills,
                'total_required': total_required
            })
    
    # Sort by readiness percentage
    job_readiness.sort(key=lambda x: x['readiness_percentage'], reverse=True)
    
    context = {
        'user_skills': user_skills,
        'user_progress': user_progress,
        'recent_tests': recent_tests,
        'job_readiness': job_readiness[:5],  # Top 5 matches
    }
    return render(request, 'core/dashboard.html', context)

@login_required
def skills_list(request):
    """List all skills"""
    skills = Skill.objects.all().order_by('name')
    user_skills = UserSkill.objects.filter(user=request.user).values_list('skill_id', flat=True)
    
    paginator = Paginator(skills, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'user_skills': user_skills,
    }
    return render(request, 'core/skills_list.html', context)

@login_required
def add_user_skill(request):
    """Add skill to user profile"""
    if request.method == 'POST':
        form = UserSkillForm(request.POST, user=request.user)
        if form.is_valid():
            user_skill = form.save(commit=False)
            user_skill.user = request.user
            user_skill.save()
            
            # Create progress entry
            UserProgress.objects.get_or_create(
                user=request.user,
                skill=user_skill.skill,
                defaults={'status': 'not_started'}
            )
            
            messages.success(request, f'Skill "{user_skill.skill.name}" added successfully!')
            return redirect('my_skills')
    else:
        form = UserSkillForm(user=request.user)
    
    return render(request, 'core/add_skill.html', {'form': form})

@login_required
def my_skills(request):
    """User's skills page"""
    user_skills = UserSkill.objects.filter(user=request.user).select_related('skill')
    return render(request, 'core/my_skills.html', {'user_skills': user_skills})

@login_required
def assessments_list(request):
    """List available assessments"""
    assessments = Assessment.objects.filter(is_active=True).select_related('skill')
    
    # Get user's completed assessments
    completed_assessments = TestResult.objects.filter(user=request.user).values_list('assessment_id', flat=True)
    
    context = {
        'assessments': assessments,
        'completed_assessments': completed_assessments,
    }
    return render(request, 'core/assessments_list.html', context)

@login_required
def take_assessment(request, assessment_id):
    """Take an assessment"""
    assessment = get_object_or_404(Assessment, id=assessment_id, is_active=True)
    questions = assessment.questions.all()
    
    if request.method == 'POST':
        form = AssessmentAnswerForm(questions, request.POST)
        if form.is_valid():
            correct_answers = 0
            total_questions = len(questions)
            
            for question in questions:
                user_answer = form.cleaned_data[f'question_{question.id}']
                if user_answer == question.correct_answer:
                    correct_answers += 1
            
            score = (correct_answers / total_questions) * 100
            passed = score >= assessment.passing_score
            
            # Save test result
            TestResult.objects.create(
                user=request.user,
                assessment=assessment,
                score=round(score),
                total_questions=total_questions,
                correct_answers=correct_answers,
                time_taken=assessment.time_limit,  # Simplified - in real app, track actual time
                passed=passed
            )
            
            # Update user skill level if passed
            if passed:
                user_skill, created = UserSkill.objects.get_or_create(
                    user=request.user,
                    skill=assessment.skill,
                    defaults={'proficiency_level': assessment.difficulty_level, 'self_assessed': False}
                )
                if not created and assessment.difficulty_level == 'advanced':
                    user_skill.proficiency_level = 'advanced'
                    user_skill.self_assessed = False
                    user_skill.save()
            
            messages.success(request, f'Assessment completed! Score: {round(score)}%')
            return redirect('assessment_result', assessment_id=assessment.id)
    else:
        form = AssessmentAnswerForm(questions)
    
    context = {
        'assessment': assessment,
        'form': form,
        'questions': questions,
    }
    return render(request, 'core/take_assessment.html', context)

@login_required
def assessment_result(request, assessment_id):
    """Show assessment result"""
    assessment = get_object_or_404(Assessment, id=assessment_id)
    result = TestResult.objects.filter(user=request.user, assessment=assessment).order_by('-completed_at').first()
    
    if not result:
        messages.error(request, 'No test result found.')
        return redirect('assessments_list')
    
    context = {
        'assessment': assessment,
        'result': result,
    }
    return render(request, 'core/assessment_result.html', context)

@login_required
def job_roles_list(request):
    """List job roles with matching"""
    job_roles = JobRole.objects.all()
    user_skills = UserSkill.objects.filter(user=request.user)
    
    job_matches = []
    for job_role in job_roles:
        required_skills = JobRoleSkill.objects.filter(job_role=job_role).select_related('skill')
        total_required = required_skills.count()
        
        matched_skills = []
        missing_skills = []
        
        for req_skill in required_skills:
            user_skill = user_skills.filter(skill=req_skill.skill).first()
            if user_skill and user_skill.proficiency_level >= req_skill.required_level:
                matched_skills.append({
                    'skill': req_skill.skill,
                    'required_level': req_skill.required_level,
                    'user_level': user_skill.proficiency_level
                })
            else:
                missing_skills.append({
                    'skill': req_skill.skill,
                    'required_level': req_skill.required_level,
                    'user_level': user_skill.proficiency_level if user_skill else None
                })
        
        readiness_percentage = (len(matched_skills) / total_required * 100) if total_required > 0 else 0
        
        job_matches.append({
            'job_role': job_role,
            'matched_skills': matched_skills,
            'missing_skills': missing_skills,
            'readiness_percentage': round(readiness_percentage, 1),
            'total_required': total_required
        })
    
    # Sort by readiness percentage
    job_matches.sort(key=lambda x: x['readiness_percentage'], reverse=True)
    
    return render(request, 'core/job_roles_list.html', {'job_matches': job_matches})

@login_required
def progress_tracker(request):
    """Track learning progress"""
    user_progress = UserProgress.objects.filter(user=request.user).select_related('skill')
    
    if request.method == 'POST':
        progress_id = request.POST.get('progress_id')
        new_status = request.POST.get('status')
        new_percentage = request.POST.get('percentage', 0)
        
        progress = get_object_or_404(UserProgress, id=progress_id, user=request.user)
        progress.status = new_status
        progress.progress_percentage = int(new_percentage)
        progress.save()
        
        messages.success(request, 'Progress updated successfully!')
        return redirect('progress_tracker')
    
    return render(request, 'core/progress_tracker.html', {'user_progress': user_progress})

# Admin Views
@user_passes_test(is_admin)
def admin_dashboard(request):
    """Admin dashboard with analytics"""
    total_users = User.objects.filter(userprofile__role='student').count()
    total_skills = Skill.objects.count()
    total_assessments = Assessment.objects.count()
    total_tests_taken = TestResult.objects.count()
    
    # Popular skills
    popular_skills = UserSkill.objects.values('skill__name').annotate(
        count=Count('skill')
    ).order_by('-count')[:5]
    
    # Average scores by skill
    skill_performance = TestResult.objects.values('assessment__skill__name').annotate(
        avg_score=Avg('score'),
        total_attempts=Count('id')
    ).order_by('-avg_score')[:5]
    
    # Recent activity
    recent_tests = TestResult.objects.select_related('user', 'assessment__skill').order_by('-completed_at')[:10]
    
    context = {
        'total_users': total_users,
        'total_skills': total_skills,
        'total_assessments': total_assessments,
        'total_tests_taken': total_tests_taken,
        'popular_skills': popular_skills,
        'skill_performance': skill_performance,
        'recent_tests': recent_tests,
    }
    return render(request, 'core/admin_dashboard.html', context)

@user_passes_test(is_admin)
def manage_skills(request):
    """Manage skills (admin only)"""
    if request.method == 'POST':
        form = SkillForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Skill added successfully!')
            return redirect('manage_skills')
    else:
        form = SkillForm()
    
    skills = Skill.objects.all().order_by('name')
    return render(request, 'core/manage_skills.html', {'form': form, 'skills': skills})

@user_passes_test(is_admin)
def manage_assessments(request):
    """Manage assessments (admin only)"""
    if request.method == 'POST':
        form = AssessmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Assessment created successfully!')
            return redirect('manage_assessments')
    else:
        form = AssessmentForm()
    
    assessments = Assessment.objects.all().select_related('skill').order_by('-created_at')
    return render(request, 'core/manage_assessments.html', {'form': form, 'assessments': assessments})

@login_required
def profile(request):
    """User profile page"""
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user.userprofile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=request.user.userprofile)
    
    # Calculate passed tests
    passed_tests = request.user.testresult_set.filter(passed=True).count()
    
    context = {
        'form': form,
        'passed_tests': passed_tests,
    }
    return render(request, 'core/profile.html', context)