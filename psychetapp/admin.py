from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Department, Group, Survey, Question, Option, StudentAnswer, SurveyResponse

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'course', 'department', 'group', 'is_staff', 'date_joined')
    list_filter = ('role', 'course', 'department', 'is_staff', 'is_superuser')
    fieldsets = UserAdmin.fieldsets + (
        ('Role Info', {'fields': ('role', 'course', 'department', 'group')}),
    )
    actions = ['make_superadmin', 'reset_password']

    def make_superadmin(self, request, queryset):
        for user in queryset:
            user.is_superuser = True
            user.is_staff = True
            user.role = 'superadmin'
            user.save()
    make_superadmin.short_description = "Mark as superadmin"

    def reset_password(self, request, queryset):
        for user in queryset:
            user.set_unusable_password()
            user.save()
    reset_password.short_description = "Reset password (unusable)"

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ('name', 'department', 'course')

@admin.register(Survey)
class SurveyAdmin(admin.ModelAdmin):
    list_display = ('title', 'psychologist', 'created_at')
    filter_horizontal = ('groups',)

class OptionInline(admin.TabularInline):
    model = Option
    extra = 3

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text', 'survey', 'order')
    inlines = [OptionInline]

@admin.register(StudentAnswer)
class StudentAnswerAdmin(admin.ModelAdmin):
    list_display = ('student', 'question', 'option', 'answered_at')
    list_filter = ('answered_at',)


@admin.register(SurveyResponse)
class SurveyResponseAdmin(admin.ModelAdmin):
    list_display = ('student', 'survey', 'total_score', 'result_label', 'submitted_at')
    list_filter = ('submitted_at',)
