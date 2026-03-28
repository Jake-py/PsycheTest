from django.contrib.auth.models import AbstractUser
from django.db import models


COURSE_CHOICES = (
    (1, '1'),
    (2, '2'),
    (3, '3'),
    (4, '4'),
)


class Department(models.Model):
    name = models.CharField(max_length=150, unique=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('superadmin', 'Super Admin'),
        ('psychologist', 'Psychologist'),
        ('student', 'Student'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    course = models.PositiveSmallIntegerField(choices=COURSE_CHOICES, blank=True, null=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, blank=True, null=True, related_name='students')
    group = models.ForeignKey('Group', on_delete=models.SET_NULL, blank=True, null=True, related_name='students')

    def __str__(self):
        return self.username


class Group(models.Model):
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='groups')
    course = models.PositiveSmallIntegerField(choices=COURSE_CHOICES)

    class Meta:
        ordering = ['course', 'department__name', 'name']
        constraints = [
            models.UniqueConstraint(fields=['name', 'department', 'course'], name='unique_group_per_department_course'),
        ]

    def __str__(self):
        return f"{self.name} ({self.department}, {self.course})"

class Survey(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    psychologist = models.ForeignKey(CustomUser, on_delete=models.CASCADE, limit_choices_to={'role': 'psychologist'})
    groups = models.ManyToManyField(Group, blank=True)
    low_label = models.CharField(max_length=100, default='Не здоров')
    medium_label = models.CharField(max_length=100, default='Средний')
    high_label = models.CharField(max_length=100, default='Здоров')
    low_color = models.CharField(max_length=20, default='#dc3545')
    medium_color = models.CharField(max_length=20, default='#ffc107')
    high_color = models.CharField(max_length=20, default='#198754')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

class Question(models.Model):
    survey = models.ForeignKey(Survey, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField()
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

class Option(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    text = models.CharField(max_length=200)
    score = models.SmallIntegerField(default=0)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

class StudentAnswer(models.Model):
    student = models.ForeignKey(CustomUser, on_delete=models.CASCADE, limit_choices_to={'role': 'student'})
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    option = models.ForeignKey(Option, on_delete=models.CASCADE)
    answered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['student', 'question'], name='unique_student_answer_per_question'),
        ]


class SurveyResponse(models.Model):
    student = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='survey_responses')
    survey = models.ForeignKey(Survey, on_delete=models.CASCADE, related_name='responses')
    total_score = models.IntegerField(default=0)
    result_label = models.CharField(max_length=100, blank=True)
    result_color = models.CharField(max_length=20, blank=True)
    submitted_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['student', 'survey'], name='unique_student_survey_response'),
        ]
