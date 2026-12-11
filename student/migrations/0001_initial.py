from django.db import migrations, models
import django.core.validators


def replace_old_student_table(apps, schema_editor):
    table_names = set(schema_editor.connection.introspection.table_names())
    old_table = 'students_students'
    new_table = 'student_student'

    if old_table in table_names and new_table not in table_names:
        quote_name = schema_editor.quote_name
        schema_editor.execute(
            f'ALTER TABLE {quote_name(old_table)} RENAME TO {quote_name(new_table)}'
        )
    elif new_table not in table_names:
        schema_editor.create_model(apps.get_model('student', 'Student'))


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunPython(
                    replace_old_student_table,
                    migrations.RunPython.noop,
                ),
            ],
            state_operations=[
                migrations.CreateModel(
                    name='Student',
                    fields=[
                        ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                        ('name', models.CharField(max_length=50)),
                        ('age', models.IntegerField(validators=[django.core.validators.MinValueValidator(17), django.core.validators.MaxValueValidator(99)])),
                        ('gpa', models.FloatField(validators=[django.core.validators.MinValueValidator(0.0), django.core.validators.MaxValueValidator(4.0)])),
                        ('email', models.EmailField(blank=True, max_length=254, null=True, unique=True)),
                        ('student_id', models.CharField(blank=True, max_length=12, null=True, unique=True)),
                        ('date_of_birth', models.DateField(blank=True, null=True)),
                        ('phone', models.CharField(blank=True, max_length=20)),
                        ('major', models.CharField(blank=True, max_length=100)),
                        ('academic_year', models.CharField(choices=[('freshman', 'Freshman'), ('sophomore', 'Sophomore'), ('junior', 'Junior'), ('senior', 'Senior'), ('graduate', 'Graduate')], default='freshman', max_length=20)),
                        ('enrollment_status', models.CharField(choices=[('active', 'Active'), ('on_leave', 'On Leave'), ('graduated', 'Graduated'), ('withdrawn', 'Withdrawn')], default='active', max_length=20)),
                        ('city', models.CharField(blank=True, max_length=100)),
                        ('state', models.CharField(blank=True, max_length=50)),
                    ],
                ),
            ],
        ),
    ]
