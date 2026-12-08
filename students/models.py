from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
# Create your models here.
class Students(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField(validators=[MinValueValidator(17), MaxValueValidator(99)])
    gpa = models.FloatField(validators=[MinValueValidator(0.0), MaxValueValidator(4.0)])