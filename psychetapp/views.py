from collections import defaultdict

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db import transaction
from django.db.models import Count, Prefetch
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views import View
from django.views.generic import CreateView, ListView

from .forms import CustomUserCreationForm, DepartmentForm, GroupForm, PsychologistLoginForm, SurveyForm
from .i18n import DEFAULT_LANGUAGE, SUPPORTED_LANGUAGES, normalize_language, translate
from .models import COURSE_CHOICES, CustomUser, Department, Group, Option, Question, StudentAnswer, Survey, SurveyResponse


def get_language(request):
    return normalize_language(request.session.get('site_language', DEFAULT_LANGUAGE))


def translated_message(request, level, key):
    getattr(messages, level)(request, translate(key, get_language(request)))


def role_required(role):
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated or request.user.role != role:
                translated_message(request, 'error', 'access_denied')
                return redirect('login')
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


def home(request):
    return render(request, 'home.html')


def set_site_language(request, language_code):
    request.session['site_language'] = normalize_language(language_code)
    next_url = request.GET.get('next') or request.META.get('HTTP_REFERER') or reverse('home')
    return HttpResponseRedirect(next_url)


@login_required
def dashboard(request):
    role = request.user.role
    if role == 'superadmin':
        return redirect('user_list')
    if role == 'psychologist':
        return redirect('psych_dashboard')
    if role == 'student':
        return redirect('student_dashboard')
    return redirect('login')


class StudentRegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('dashboard')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['language'] = get_language(self.request)
        return kwargs

    def form_valid(self, form):
        self.object = form.save()
        login(self.request, self.object)
        translated_message(self.request, 'success', 'registration_success')
        return redirect(self.get_success_url())

    def form_invalid(self, form):
        translated_message(self.request, 'error', 'registration_invalid')
        return super().form_invalid(form)


class LocalizedLoginView(LoginView):
    template_name = 'registration/login.html'
    authentication_form = PsychologistLoginForm

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['language'] = get_language(self.request)
        return kwargs


class LocalizedLogoutView(LogoutView):
    next_page = reverse_lazy('home')


def build_course_tree():
    courses = []
    groups = Group.objects.select_related('department').prefetch_related(
        Prefetch('students', queryset=CustomUser.objects.filter(role='student').order_by('username'))
    )
    grouped = defaultdict(lambda: defaultdict(list))
    for group in groups:
        grouped[group.course][group.department].append(group)
    for course_value, _label in COURSE_CHOICES:
        departments = []
        for department in sorted(grouped[course_value].keys(), key=lambda item: item.name):
            departments.append({
                'department': department,
                'groups': grouped[course_value][department],
            })
        courses.append({
            'course': course_value,
            'departments': departments,
        })
    return courses


class UserListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = CustomUser
    template_name = 'superadmin/user_list.html'
    context_object_name = 'users'

    def test_func(self):
        return self.request.user.role == 'superadmin'

    def get_queryset(self):
        return CustomUser.objects.select_related('department', 'group').order_by('role', 'username')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        language = get_language(self.request)
        context['department_form'] = DepartmentForm(language=language)
        context['group_form'] = GroupForm(language=language)
        context['course_tree'] = build_course_tree()
        return context


class DepartmentCreateView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.role == 'superadmin'

    def post(self, request, *args, **kwargs):
        form = DepartmentForm(request.POST, language=get_language(request))
        if form.is_valid():
            form.save()
            translated_message(request, 'success', 'department_added')
        else:
            translated_message(request, 'error', 'registration_invalid')
        return redirect('user_list')


class GroupCreateView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.role == 'superadmin'

    def post(self, request, *args, **kwargs):
        form = GroupForm(request.POST, language=get_language(request))
        if form.is_valid():
            form.save()
            translated_message(request, 'success', 'group_added')
        else:
            translated_message(request, 'error', 'registration_invalid')
        return redirect('user_list')


@role_required('psychologist')
def psych_dashboard(request):
    surveys = Survey.objects.filter(psychologist=request.user).prefetch_related('groups')
    groups = Group.objects.select_related('department').all()
    return render(request, 'psychologist/dashboard.html', {'surveys': surveys, 'groups': groups})


class SurveyCreateView(LoginRequiredMixin, UserPassesTestMixin, View):
    template_name = 'psychologist/survey_form.html'
    success_url = reverse_lazy('psych_dashboard')

    def test_func(self):
        return self.request.user.role == 'psychologist'

    def dispatch(self, request, *args, **kwargs):
        if not self.test_func():
            translated_message(request, 'error', 'access_denied')
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request, *args, **kwargs):
        form = SurveyForm(language=get_language(request))
        return render(request, self.template_name, {'form': form})

    def post(self, request, *args, **kwargs):
        language = get_language(request)
        form = SurveyForm(request.POST, language=language)
        question_payload = self.parse_questions(request.POST)

        if form.is_valid() and question_payload:
            with transaction.atomic():
                survey = form.save(commit=False)
                survey.psychologist = request.user
                survey.save()
                form.save_m2m()

                for question_index, question_data in enumerate(question_payload):
                    question = Question.objects.create(
                        survey=survey,
                        text=question_data['text'],
                        order=question_index,
                    )
                    for option_index, option_data in enumerate(question_data['options']):
                        Option.objects.create(
                            question=question,
                            text=option_data['text'],
                            score=option_data['score'],
                            order=option_index,
                        )

            translated_message(request, 'success', 'survey_created')
            return redirect(self.success_url)

        if not question_payload:
            translated_message(request, 'error', 'question_required')
        else:
            translated_message(request, 'error', 'survey_saved_error')
        return render(request, self.template_name, {'form': form})

    def parse_questions(self, data):
        questions = []
        question_indices = sorted({
            int(key.split('_')[2])
            for key in data.keys()
            if key.startswith('question_text_')
        })

        for question_index in question_indices:
            question_text = data.get(f'question_text_{question_index}', '').strip()
            if not question_text:
                continue
            options = []
            option_indices = sorted({
                int(key.split('_')[3])
                for key in data.keys()
                if key.startswith(f'option_text_{question_index}_')
            })
            for option_index in option_indices:
                option_text = data.get(f'option_text_{question_index}_{option_index}', '').strip()
                score_value = data.get(f'option_score_{question_index}_{option_index}', '').strip()
                if not option_text:
                    continue
                try:
                    score = int(score_value)
                except ValueError:
                    score = 0
                options.append({'text': option_text, 'score': score})
            if len(options) >= 2:
                questions.append({'text': question_text, 'options': options[:5]})
        return questions


@role_required('student')
def student_dashboard(request):
    surveys = Survey.objects.filter(groups=request.user.group).distinct().prefetch_related('groups')
    responses = {
        response.survey_id: response
        for response in SurveyResponse.objects.filter(student=request.user, survey__in=surveys)
    }
    survey_cards = [
        {'survey': survey, 'response': responses.get(survey.id)}
        for survey in surveys
    ]
    return render(request, 'student/dashboard.html', {'survey_cards': survey_cards})


@role_required('student')
def take_survey(request, survey_id):
    survey = get_object_or_404(
        Survey.objects.prefetch_related('questions__options'),
        id=survey_id,
        groups=request.user.group,
    )

    if request.method == 'POST':
        total_score = 0
        selected_options = []
        for question in survey.questions.all():
            option_id = request.POST.get(f'question_{question.id}')
            option = question.options.filter(id=option_id).first()
            if option is None:
                translated_message(request, 'error', 'registration_invalid')
                return render(request, 'student/take_survey.html', {'survey': survey})
            selected_options.append((question, option))
            total_score += option.score

        min_total = sum(question.options.order_by('score').first().score for question in survey.questions.all())
        max_total = sum(question.options.order_by('-score').first().score for question in survey.questions.all())
        result_label, result_color = calculate_result(survey, total_score, min_total, max_total)

        with transaction.atomic():
            SurveyResponse.objects.update_or_create(
                student=request.user,
                survey=survey,
                defaults={
                    'total_score': total_score,
                    'result_label': result_label,
                    'result_color': result_color,
                },
            )
            StudentAnswer.objects.filter(student=request.user, question__survey=survey).delete()
            StudentAnswer.objects.bulk_create([
                StudentAnswer(student=request.user, question=question, option=option)
                for question, option in selected_options
            ])

        translated_message(request, 'success', 'survey_completed')
        return redirect('student_dashboard')

    return render(request, 'student/take_survey.html', {'survey': survey})


def calculate_result(survey, total_score, min_total, max_total):
    if max_total == min_total:
        ratio = 1
    else:
        ratio = (total_score - min_total) / (max_total - min_total)
    if ratio <= 0.33:
        return survey.low_label, survey.low_color
    if ratio <= 0.66:
        return survey.medium_label, survey.medium_color
    return survey.high_label, survey.high_color


@login_required
def stats(request):
    if request.user.role != 'psychologist':
        return redirect('login')
    answers = StudentAnswer.objects.filter(
        question__survey__psychologist=request.user
    ).values('question__survey__title', 'option__text').annotate(count=Count('id')).order_by('question__survey__title', '-count')
    return render(request, 'stats.html', {'stats': answers})
