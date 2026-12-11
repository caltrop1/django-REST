from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
# Create your models here.
class Student(models.Model):
    class AcademicYear(models.TextChoices):
        FRESHMAN = 'freshman', 'Freshman'
        SOPHOMORE = 'sophomore', 'Sophomore'
        JUNIOR = 'junior', 'Junior'
        SENIOR = 'senior', 'Senior'
        GRADUATE = 'graduate', 'Graduate'

    class EnrollmentStatus(models.TextChoices):
        ACTIVE = 'active', 'Active'
        ON_LEAVE = 'on_leave', 'On Leave'
        GRADUATED = 'graduated', 'Graduated'
        WITHDRAWN = 'withdrawn', 'Withdrawn'

    name = models.CharField(max_length=50)
    age = models.IntegerField(validators=[MinValueValidator(17), MaxValueValidator(99)])
    gpa = models.FloatField(validators=[MinValueValidator(0.0), MaxValueValidator(4.0)])
    email = models.EmailField(unique=True, null=True, blank=True)
    student_id = models.CharField(max_length=12, unique=True, null=True, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    major = models.CharField(max_length=100, blank=True)
    academic_year = models.CharField(
        max_length=20,
        choices=AcademicYear.choices,
        default=AcademicYear.FRESHMAN,
    )
    enrollment_status = models.CharField(
        max_length=20,
        choices=EnrollmentStatus.choices,
        default=EnrollmentStatus.ACTIVE,
    )
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=50, blank=True)
class Teacher(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    employee_id = models.CharField(max_length=12, unique=True)
    department = models.CharField(max_length=100)
    title = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    office = models.CharField(max_length=100, blank=True)
    years_experience = models.PositiveIntegerField(default=0)
    