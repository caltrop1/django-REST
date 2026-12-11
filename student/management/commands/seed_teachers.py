from django.core.management.base import BaseCommand

from student.models import Teacher


class Command(BaseCommand):
    help = 'Replace existing teacher records with realistic sample data.'

    def handle(self, *args, **options):
        teachers = [
            ('Dr. Olivia Carter', 'olivia.carter@example.edu', 'EMP2026001',
             'Computer Science', 'Professor', '(555) 210-1101', 'Science Hall 314', 18),
            ('Prof. Daniel Kim', 'daniel.kim@example.edu', 'EMP2026002',
             'Mathematics', 'Associate Professor', '(555) 210-1102', 'Newton Hall 208', 12),
            ('Dr. Priya Shah', 'priya.shah@example.edu', 'EMP2026003',
             'Biology', 'Professor', '(555) 210-1103', 'Life Sciences 422', 21),
            ('Marcus Rivera', 'marcus.rivera@example.edu', 'EMP2026004',
             'Business Administration', 'Assistant Professor', '(555) 210-1104', 'Business Center 305', 8),
            ('Dr. Hannah Brooks', 'hannah.brooks@example.edu', 'EMP2026005',
             'Psychology', 'Professor', '(555) 210-1105', 'Humanities 118', 16),
            ('James Okafor', 'james.okafor@example.edu', 'EMP2026006',
             'Mechanical Engineering', 'Senior Lecturer', '(555) 210-1106', 'Engineering Lab 210', 14),
            ('Dr. Elena Martinez', 'elena.martinez@example.edu', 'EMP2026007',
             'English Literature', 'Associate Professor', '(555) 210-1107', 'Humanities 240', 11),
            ('Prof. Samuel Green', 'samuel.green@example.edu', 'EMP2026008',
             'Political Science', 'Professor', '(555) 210-1108', 'Civic Hall 512', 24),
            ('Dr. Mei Chen', 'mei.chen@example.edu', 'EMP2026009',
             'Economics', 'Assistant Professor', '(555) 210-1109', 'Business Center 402', 7),
            ('Linda Thompson', 'linda.thompson@example.edu', 'EMP2026010',
             'Nursing', 'Clinical Instructor', '(555) 210-1110', 'Health Sciences 126', 19),
            ('Dr. Robert Lewis', 'robert.lewis@example.edu', 'EMP2026011',
             'Architecture', 'Associate Professor', '(555) 210-1111', 'Design Studio 330', 13),
            ('Dr. Sofia Bennett', 'sofia.bennett@example.edu', 'EMP2026012',
             'History', 'Professor', '(555) 210-1112', 'Humanities 315', 20),
        ]

        Teacher.objects.all().delete()
        Teacher.objects.bulk_create([
            Teacher(
                name=name,
                email=email,
                employee_id=employee_id,
                department=department,
                title=title,
                phone=phone,
                office=office,
                years_experience=years_experience,
            )
            for (
                name,
                email,
                employee_id,
                department,
                title,
                phone,
                office,
                years_experience,
            ) in teachers
        ])
        self.stdout.write(self.style.SUCCESS(
            f'Replaced all teacher records with {len(teachers)} realistic records.'
        ))
