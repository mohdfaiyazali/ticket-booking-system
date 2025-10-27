from django.db import models
import datetime


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=255)
    message = models.TextField()


class Admin(models.Model):
    email = models.EmailField(max_length=100)
    password = models.CharField(max_length=100)

    class Meta:
        db_table = "Admin"


class Student(models.Model):
    student_name = models.CharField(max_length=150)
    place_of_birth = models.CharField(max_length=255)
    mother_tongue = models.CharField(max_length=50, default="English")
    date_of_birth = models.DateField()
    todays_date = models.DateTimeField(auto_now=True)

    aadhar_no = models.BigIntegerField(default=0)
    # gr_no = models.CharField(max_length=8, unique=True,
    # validators=[RegexValidator(r'^\d{8}$', 'GR No must be 8 digits')])


class Notifications(models.Model):
    title = models.CharField(max_length=100)
    date = models.DateTimeField(auto_now=True)
    description = models.TextField()

    class Meta:
        db_table = "Notifications"

