from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import (
    Skill, JobRole, JobRoleSkill, UserSkill, Assessment, 
    Question, TestResult, UserProgress, UserProfile
)

# Inline classes for better admin interface
class JobRoleSkillInline(admin.TabularInline):
    model = JobRoleSkill
    extra = 1

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    fields = ['question_text', 'option_a', 'option_b', 'option_c', 'option_d', 'correct_answer']

class UserSkillInline(admin.TabularInline):
    model = UserSkill
    extra = 0

class UserProgressInline(admin.TabularInline):
    model = UserProgress
    extra = 0

# Custom admin classes
@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['name', 'description']
    ordering = ['name']

@admin.register(JobRole)
class JobRoleAdmin(admin.ModelAdmin):
    list_display = ['title', 'experience_level', 'created_at']
    list_filter = ['experience_level', 'created_at']
    search_fields = ['title', 'description']
    inlines = [JobRoleSkillInline]
    ordering = ['title']

@admin.register(UserSkill)
class UserSkillAdmin(admin.ModelAdmin):
    list_display = ['user', 'skill', 'proficiency_level', 'self_assessed', 'updated_at']
    list_filter = ['proficiency_level', 'self_assessed', 'skill__category']
    search_fields = ['user__username', 'skill__name']
    ordering = ['user__username', 'skill__name']

@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = ['title', 'skill', 'difficulty_level', 'time_limit', 'passing_score', 'is_active']
    list_filter = ['skill', 'difficulty_level', 'is_active']
    search_fields = ['title', 'skill__name']
    inlines = [QuestionInline]
    ordering = ['skill__name', 'title']

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['assessment', 'question_text_short', 'correct_answer']
    list_filter = ['assessment__skill', 'correct_answer']
    search_fields = ['question_text', 'assessment__title']
    
    def question_text_short(self, obj):
        return obj.question_text[:50] + "..." if len(obj.question_text) > 50 else obj.question_text
    question_text_short.short_description = 'Question'

@admin.register(TestResult)
class TestResultAdmin(admin.ModelAdmin):
    list_display = ['user', 'assessment', 'score', 'passed', 'completed_at']
    list_filter = ['passed', 'assessment__skill', 'completed_at']
    search_fields = ['user__username', 'assessment__title']
    readonly_fields = ['completed_at']
    ordering = ['-completed_at']

@admin.register(UserProgress)
class UserProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'skill', 'status', 'progress_percentage', 'last_activity']
    list_filter = ['status', 'skill__category']
    search_fields = ['user__username', 'skill__name']
    ordering = ['user__username', 'skill__name']

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'role', 'phone', 'created_at']
    list_filter = ['role', 'created_at']
    search_fields = ['user__username', 'user__email']
    ordering = ['user__username']

# Extend User admin to include profile
class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False

class CustomUserAdmin(UserAdmin):
    inlines = [UserProfileInline, UserSkillInline, UserProgressInline]

# Re-register User admin
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

# Customize admin site
admin.site.site_header = "SkillSync Administration"
admin.site.site_title = "SkillSync Admin"
admin.site.index_title = "Welcome to SkillSync Administration"