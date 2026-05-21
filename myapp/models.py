from django.db import models


class Student(models.Model):
    name=models.CharField(max_length=15)
    age=models.IntegerField()
    course=models.CharField(max_length=20)