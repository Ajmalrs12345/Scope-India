from django.db import models

# Create your models here.

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()

    def __str__(self):
        return self.name
    


# from django.db import models

# class Student(models.Model):
#     first_name = models.CharField(max_length=100)
#     last_name = models.CharField(max_length=100)
#     gender = models.CharField(max_length=10)
#     dob = models.DateField()
#     email = models.EmailField()
#     phone = models.CharField(max_length=15)

#     country = models.CharField(max_length=100)
#     state = models.CharField(max_length=100)
#     city = models.CharField(max_length=100)

#     hobbies = models.TextField()
#     avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)

#     otp = models.CharField(max_length=6, blank=True, null=True)

#     is_verified = models.BooleanField(default=False)

#     password = models.CharField(max_length=100, null=True, blank=True)
#     # is_temp_password = models.BooleanField(default=True)

#     def __str__(self):
#         return f"{self.first_name} ({self.email})"

class Course(models.Model):
    name = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    fee = models.IntegerField()

    def __str__(self):
        return self.name


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    dob = models.DateField()
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)

    country = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    city = models.CharField(max_length=100)

    hobbies = models.TextField()
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)

    otp = models.CharField(max_length=6, blank=True, null=True)

    is_verified = models.BooleanField(default=False)

    password = models.CharField(max_length=100, null=True, blank=True)
    is_temp_password = models.BooleanField(default=True)

    courses = models.ManyToManyField(Course, blank=True)

    def __str__(self):
        return f"{self.first_name} ({self.email})"
    


