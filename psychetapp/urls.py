from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('language/<str:language_code>/', views.set_site_language, name='set_site_language'),
    path('login/', views.LocalizedLoginView.as_view(), name='login'),
    path('accounts/login/', views.LocalizedLoginView.as_view(), name='accounts_login'),
    path('logout/', views.LocalizedLogoutView.as_view(), name='logout'),
    path('accounts/logout/', views.LocalizedLogoutView.as_view(), name='accounts_logout'),
    path('register/', views.StudentRegisterView.as_view(), name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('users/', views.UserListView.as_view(), name='user_list'),
    path('departments/create/', views.DepartmentCreateView.as_view(), name='department_create'),
    path('groups/create/', views.GroupCreateView.as_view(), name='group_create'),
    path('psych-dashboard/', views.psych_dashboard, name='psych_dashboard'),
    path('survey/create/', views.SurveyCreateView.as_view(), name='survey_create'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
    path('survey/<int:survey_id>/take/', views.take_survey, name='take_survey'),
    path('stats/', views.stats, name='stats'),
    # More survey take etc later
]
