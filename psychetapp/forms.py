from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout
from .i18n import DEFAULT_LANGUAGE, translate
from .models import COURSE_CHOICES, CustomUser, Department, Group, Survey

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'course', 'department', 'group', 'password1', 'password2')

    def __init__(self, *args, language=DEFAULT_LANGUAGE, **kwargs):
        super().__init__(*args, **kwargs)
        self.language = language
        self.fields['username'].label = translate('username', language)
        self.fields['email'].label = translate('email', language)
        self.fields['course'].label = translate('course', language)
        self.fields['department'].label = translate('department', language)
        self.fields['group'].label = translate('group', language)
        self.fields['password1'].label = translate('password', language)
        self.fields['password2'].label = translate('confirm_password', language)
        self.fields['department'].queryset = Department.objects.all()
        self.fields['group'].queryset = Group.objects.select_related('department').all()
        self.fields['group'].label_from_instance = lambda obj: f"{obj.course} / {obj.department.name} / {obj.name}"
        self.fields['course'].choices = [('', '---------')] + list(COURSE_CHOICES)
        self.fields['course'].required = True
        self.fields['department'].required = True
        self.fields['group'].required = True
        self.helper = FormHelper()
        self.helper.layout = Layout(
            'username',
            'email',
            'course',
            'department',
            'group',
            'password1',
            'password2'
        )

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'student'
        if commit:
            user.save()
        return user

    def clean(self):
        cleaned_data = super().clean()
        course = cleaned_data.get('course')
        department = cleaned_data.get('department')
        group = cleaned_data.get('group')
        if group and department and group.department_id != department.id:
            self.add_error('group', forms.ValidationError({
                'ru': 'Выбранная группа не относится к указанной кафедре.',
                'uz': "Tanlangan guruh ko'rsatilgan kafedraga tegishli emas.",
                'en': 'The selected group does not belong to the chosen department.',
            }[self.language]))
        if group and course and group.course != course:
            self.add_error('group', forms.ValidationError({
                'ru': 'Выбранная группа не относится к указанному курсу.',
                'uz': "Tanlangan guruh ko'rsatilgan kursga tegishli emas.",
                'en': 'The selected group does not belong to the chosen course.',
            }[self.language]))
        return cleaned_data

class PsychologistLoginForm(AuthenticationForm):
    def __init__(self, *args, language=DEFAULT_LANGUAGE, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = translate('username', language)
        self.fields['password'].label = translate('password', language)
        self.error_messages['invalid_login'] = translate('invalid_login', language)
        self.error_messages['inactive'] = translate('inactive_account', language)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            'username',
            'password'
        )


class SurveyForm(forms.ModelForm):
    groups = forms.ModelMultipleChoiceField(
        queryset=Group.objects.select_related('department').all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )

    class Meta:
        model = Survey
        fields = [
            'title',
            'description',
            'groups',
            'low_label',
            'low_color',
            'medium_label',
            'medium_color',
            'high_label',
            'high_color',
        ]

    def __init__(self, *args, language=DEFAULT_LANGUAGE, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].label = translate('survey_name', language)
        self.fields['description'].label = translate('survey_description', language)
        self.fields['groups'].label = translate('survey_for_groups', language)
        self.fields['low_label'].label = translate('status_label', language)
        self.fields['medium_label'].label = translate('status_label', language)
        self.fields['high_label'].label = translate('status_label', language)
        self.fields['low_color'].label = translate('status_color', language)
        self.fields['medium_color'].label = translate('status_color', language)
        self.fields['high_color'].label = translate('status_color', language)
        self.fields['low_label'].initial = translate('status_low', language)
        self.fields['medium_label'].initial = translate('status_medium', language)
        self.fields['high_label'].initial = translate('status_high', language)
        self.fields['groups'].queryset = Group.objects.select_related('department').all()
        self.fields['groups'].label_from_instance = lambda obj: f"{obj.course} / {obj.department.name} / {obj.name}"
        self.fields['groups'].required = True


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name']

    def __init__(self, *args, language=DEFAULT_LANGUAGE, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].label = translate('department', language)


class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ['course', 'department', 'name']

    def __init__(self, *args, language=DEFAULT_LANGUAGE, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['course'].label = translate('course', language)
        self.fields['department'].label = translate('department', language)
        self.fields['name'].label = translate('group', language)
