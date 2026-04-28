from django.db import models
from django.contrib.auth.models import AbstractUser

class UserModel(AbstractUser):
    USER_TYPES = [
        ('Seeker','Seeker'),
        ('Recruiter','Recruiter'),
    ]
    display_name = models.CharField(max_length=255, null=True)
    user_type = models.CharField(max_length=20, choices=USER_TYPES,null=True)

    def __str__(self):
        return f'{self.username}-{self.user_type}'


class RecruiterProfileModel(models.Model):
    recruiter = models.OneToOneField(
        UserModel,
        on_delete=models.CASCADE,
        related_name='recruiter_profile',
        null=True
    )
    company_name = models.CharField(max_length=200, null=True)
    email = models.EmailField(null=True)
    address = models.TextField(null=True)
    phone = models.CharField(max_length=20, null=True)
    logo = models.ImageField(upload_to='media/rec_logo', null=True)

    def __str__(self):
        return f'{self.recruiter.username}-{self.company_name}'
    
class SeekerProfileModel(models.Model):
    seeker = models.OneToOneField(
        UserModel,
        on_delete=models.CASCADE,
        related_name='seeker_profile',
        null=True
    )
    address = models.TextField(null=True)
    phone = models.CharField(max_length=20, null=True)
    image = models.ImageField(upload_to='media/seeker_image', null=True)

    def __str__(self):
        return f'{self.seeker.username}-{self.phone}'
    

class CategoryModel(models.Model):
    name = models.CharField(max_length=50, null=True)
    
    def __str__(self):
        return f'{self.name}'

class JobPostModel(models.Model):
    title = models.CharField(max_length=200, null=True)
    openings = models.PositiveIntegerField(null=True)
    
    category = models.ForeignKey(
        CategoryModel,
        on_delete=models.CASCADE,
        related_name='job_category',
        null=True
    )
    job_description = models.TextField(null=True)
    skills_set = models.TextField(null=True)
    salary = models.FloatField(null=True)
    deadline = models.DateField(null=True)
    created_at = models.DateField(auto_now_add=True, null=True)
    posted_by = models.ForeignKey(
        RecruiterProfileModel,
        on_delete=models.CASCADE,
        related_name='rec_job',
        null=True
    )

    def __str__(self):
        return f'{self.title}-{self.posted_by.company_name}'

class ApplyJobModel(models.Model):
    applied_by = models.ForeignKey(
        SeekerProfileModel,
        on_delete=models.CASCADE,
        related_name='seeker_apply',
        null=True
    )
    applied_job = models.ForeignKey(
        JobPostModel,
        on_delete=models.CASCADE,
        related_name='seeker_applied_job',
        null=True
    )
    resume = models.FileField(upload_to='media/resume', null=True)
    applied_at = models.DateField(null=True, auto_now_add=True)

    def __str__(self):
        return f'{self.applied_by.seeker.display_name}'
    
    