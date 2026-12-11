from datetime import date

from django.core.management.base import BaseCommand

from student.models import Student


class Command(BaseCommand):
    help = 'Replace existing student records with realistic sample data.'

    def handle(self, *args, **options):
        names = [
            ('Aaliyah Johnson', 19, 3.82), ('Mateo Garcia', 21, 3.46),
            ('Emma Thompson', 20, 3.71), ('Noah Williams', 22, 3.58),
            ('Sophia Patel', 18, 3.91), ('Liam Chen', 24, 3.34),
            ('Mia Robinson', 21, 3.67), ('Ethan Martinez', 20, 2.98),
            ('Isabella Clark', 23, 3.75), ('Lucas Anderson', 19, 3.12),
            ('Amelia Nguyen', 22, 3.88), ('Jackson Brown', 26, 3.21),
            ('Harper Davis', 20, 3.53), ('Elijah Wilson', 21, 2.84),
            ('Evelyn Moore', 18, 3.94), ('James Taylor', 24, 3.42),
            ('Charlotte Lee', 22, 3.79), ('Benjamin Harris', 20, 3.05),
            ('Aria Lewis', 23, 3.63), ('Henry Walker', 19, 3.28),
            ('Camila Hall', 21, 3.86), ('Alexander Young', 25, 3.17),
            ('Sofia Allen', 20, 3.69), ('Daniel King', 22, 2.91),
            ('Chloe Wright', 19, 3.73), ('Michael Scott', 24, 3.55),
            ('Layla Adams', 21, 3.49), ('Sebastian Baker', 23, 3.38),
            ('Zoey Nelson', 18, 3.97), ('William Carter', 27, 3.44),
        ]
        majors = [
            'Computer Science', 'Business Administration', 'Psychology',
            'Biology', 'Mechanical Engineering', 'English Literature',
            'Political Science', 'Nursing', 'Economics', 'Architecture',
        ]
        locations = [
            ('Boston', 'MA'), ('Austin', 'TX'), ('Seattle', 'WA'),
            ('Chicago', 'IL'), ('Atlanta', 'GA'), ('Denver', 'CO'),
            ('Portland', 'OR'), ('Phoenix', 'AZ'), ('Miami', 'FL'),
            ('New York', 'NY'),
        ]
        year_choices = [
            Student.AcademicYear.FRESHMAN,
            Student.AcademicYear.SOPHOMORE,
            Student.AcademicYear.JUNIOR,
            Student.AcademicYear.SENIOR,
            Student.AcademicYear.GRADUATE,
        ]
        status_choices = [
            Student.EnrollmentStatus.ACTIVE,
            Student.EnrollmentStatus.ACTIVE,
            Student.EnrollmentStatus.ACTIVE,
            Student.EnrollmentStatus.ON_LEAVE,
            Student.EnrollmentStatus.GRADUATED,
        ]

        Student.objects.all().delete()
        students = []
        for index, (name, age, gpa) in enumerate(names, start=1):
            slug = name.lower().replace(' ', '.')
            city, state = locations[index % len(locations)]
            students.append(Student(
                name=name,
                age=age,
                gpa=gpa,
                email=f'{slug}@example.edu',
                student_id=f'STU{2026000 + index}',
                date_of_birth=date(2026 - age, 3 + (index % 8), 1 + (index % 27)),
                phone=f'(555) {100 + index:03}-{1000 + index * 7}',
                major=majors[index % len(majors)],
                academic_year=year_choices[index % len(year_choices)],
                enrollment_status=status_choices[index % len(status_choices)],
                city=city,
                state=state,
            ))

        Student.objects.bulk_create(students)
        self.stdout.write(self.style.SUCCESS(
            f'Replaced all student records with {len(students)} realistic records.'
        ))
