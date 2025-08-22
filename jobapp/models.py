from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Jobseeker(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=10)
    image = models.ImageField(upload_to="profile_pics/")
    gender = models.CharField(max_length=10)
    type = models.CharField(max_length=15)

    def __str__(self):
        return self.user.first_name
    
class Employer(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=10)
    image = models.ImageField(upload_to="employer_image/")
    gender = models.CharField(max_length=10)
    type = models.CharField(max_length=15)
    status = models.CharField(max_length=20)
    company_name = models.CharField(max_length=100)

    def __str__ (self):
        return self.user.username
    
class Job(models.Model):
    company = models.ForeignKey(Employer, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    title = models.CharField(max_length=200)
    salary = models.FloatField()
    image = models.ImageField(upload_to="job_images/")  # Added a path for better structure
    description = models.TextField(max_length=400)
    experience = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    skills = models.CharField(max_length=200)
    creation_date = models.DateField()
    category = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.title} - {self.category}"
    


class Application(models.Model):
    company = models.CharField(max_length=200, default="")
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    applicant = models.ForeignKey(Jobseeker, on_delete=models.CASCADE)
    resume = models.ImageField(upload_to="resume/")
    apply_date = models.DateField()

    def __str__ (self):
        return str(self.applicant)
