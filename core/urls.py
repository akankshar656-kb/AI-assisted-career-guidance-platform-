from django.urls import path
from . import views

urlpatterns = [
    # Public pages
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    
    # User dashboard and profile
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    
    # Skills management
    path('skills/', views.skills_list, name='skills_list'),
    path('my-skills/', views.my_skills, name='my_skills'),
    path('add-skill/', views.add_user_skill, name='add_user_skill'),
    
    # Assessments
    path('assessments/', views.assessments_list, name='assessments_list'),
    path('assessment/<int:assessment_id>/take/', views.take_assessment, name='take_assessment'),
    path('assessment/<int:assessment_id>/result/', views.assessment_result, name='assessment_result'),
    
    # Job roles and matching
    path('job-roles/', views.job_roles_list, name='job_roles_list'),
    
    # Progress tracking
    path('progress/', views.progress_tracker, name='progress_tracker'),
    
    # Admin pages
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('manage-skills/', views.manage_skills, name='manage_skills'),
    path('manage-assessments/', views.manage_assessments, name='manage_assessments'),
]