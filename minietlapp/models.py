from django.db import models

# Create your models here.

class StudentRaw(models.Model):
    student_id = models.CharField(max_length=20)
    name = models.CharField(max_length=100, null=True, blank=True)
    course = models.CharField(max_length=50, null=True, blank=True)

class StudentClean(models.Model):
    student_id = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)