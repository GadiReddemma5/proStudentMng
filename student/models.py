from django.db import models

class Course(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField(blank=True, null=True)
    def __str__(self):
        return self.name
    

class Student(models.Model):
    name=models.CharField(max_length=100)
    roll_number=models.CharField(max_length=20, unique=True)
    email=models.EmailField(unique=True)
    course=models.ForeignKey(Course, on_delete=models.CASCADE)
    date_of_birth=models.DateField()
    address = models.TextField(blank=True, null=True)

    

