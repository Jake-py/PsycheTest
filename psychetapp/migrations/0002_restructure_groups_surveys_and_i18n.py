# Generated manually for expanded academic structure and survey flow.

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


def assign_default_department(apps, schema_editor):
    Department = apps.get_model('psychetapp', 'Department')
    Group = apps.get_model('psychetapp', 'Group')

    if Group.objects.exists():
        department, _created = Department.objects.get_or_create(name='Общая кафедра')
        Group.objects.filter(department__isnull=True).update(department=department)


class Migration(migrations.Migration):

    dependencies = [
        ('psychetapp', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Department',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=150, unique=True)),
            ],
            options={
                'ordering': ['name'],
            },
        ),
        migrations.AddField(
            model_name='customuser',
            name='course',
            field=models.PositiveSmallIntegerField(blank=True, choices=[(1, '1'), (2, '2'), (3, '3'), (4, '4')], null=True),
        ),
        migrations.AddField(
            model_name='customuser',
            name='department',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='students', to='psychetapp.department'),
        ),
        migrations.AddField(
            model_name='group',
            name='course',
            field=models.PositiveSmallIntegerField(choices=[(1, '1'), (2, '2'), (3, '3'), (4, '4')], default=1),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='group',
            name='department',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='groups', to='psychetapp.department'),
        ),
        migrations.AddField(
            model_name='customuser',
            name='group',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='students', to='psychetapp.group'),
        ),
        migrations.RunPython(assign_default_department, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='group',
            name='department',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='groups', to='psychetapp.department'),
        ),
        migrations.RemoveField(
            model_name='group',
            name='psychologist',
        ),
        migrations.AlterModelOptions(
            name='group',
            options={'ordering': ['course', 'department__name', 'name']},
        ),
        migrations.AddConstraint(
            model_name='group',
            constraint=models.UniqueConstraint(fields=('name', 'department', 'course'), name='unique_group_per_department_course'),
        ),
        migrations.AddField(
            model_name='option',
            name='score',
            field=models.SmallIntegerField(default=0),
        ),
        migrations.AddConstraint(
            model_name='studentanswer',
            constraint=models.UniqueConstraint(fields=('student', 'question'), name='unique_student_answer_per_question'),
        ),
        migrations.AddField(
            model_name='survey',
            name='high_color',
            field=models.CharField(default='#198754', max_length=20),
        ),
        migrations.AddField(
            model_name='survey',
            name='high_label',
            field=models.CharField(default='Здоров', max_length=100),
        ),
        migrations.AddField(
            model_name='survey',
            name='low_color',
            field=models.CharField(default='#dc3545', max_length=20),
        ),
        migrations.AddField(
            model_name='survey',
            name='low_label',
            field=models.CharField(default='Не здоров', max_length=100),
        ),
        migrations.AddField(
            model_name='survey',
            name='medium_color',
            field=models.CharField(default='#ffc107', max_length=20),
        ),
        migrations.AddField(
            model_name='survey',
            name='medium_label',
            field=models.CharField(default='Средний', max_length=100),
        ),
        migrations.CreateModel(
            name='SurveyResponse',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('total_score', models.IntegerField(default=0)),
                ('result_label', models.CharField(blank=True, max_length=100)),
                ('result_color', models.CharField(blank=True, max_length=20)),
                ('submitted_at', models.DateTimeField(auto_now=True)),
                ('student', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='survey_responses', to=settings.AUTH_USER_MODEL)),
                ('survey', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='responses', to='psychetapp.survey')),
            ],
        ),
        migrations.AddConstraint(
            model_name='surveyresponse',
            constraint=models.UniqueConstraint(fields=('student', 'survey'), name='unique_student_survey_response'),
        ),
    ]
