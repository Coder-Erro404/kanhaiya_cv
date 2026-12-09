# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator, URLValidator
from .validators import validate_pdf_upload, validate_upload_size

class Contact(models.Model):
     sno= models.AutoField(primary_key=True)
     F_name= models.CharField(max_length=255)
     L_name= models.CharField(max_length=255, blank=True)
     phone= models.CharField(max_length=13, blank=True, default='')
     email= models.EmailField(max_length=100)
     content= models.TextField()
     timeStamp=models.DateTimeField(auto_now_add=True, blank=True)
     def __str__(self):
      return "Message from " + self.F_name + ' - ' + self.email

class addblog(models.Model):
     sno= models.AutoField(primary_key=True)
     p_name= models.CharField(max_length=255)
     author= models.CharField(max_length=225)
     content= models.TextField()
     Decri= models.CharField(max_length=255)
     p_url= models.URLField(max_length=255, blank=True)
     github_url = models.URLField(blank=True)
     demo_url = models.URLField(blank=True)
     tech_stack = models.CharField(max_length=500, blank=True)
     Img = models.ImageField(upload_to='add_images', validators=[validate_upload_size])
     timeStamp=models.DateTimeField(auto_now_add=True, blank=True)
     def __str__(self):
      return "Project_Name"+ " :  "+ self.p_name

     @property
     def safe_p_url(self):
          if not self.p_url:
               return ''
          try:
               URLValidator(schemes=['http', 'https'])(self.p_url)
          except ValidationError:
               return ''
          return self.p_url

class PortfolioProfile(models.Model):
     name = models.CharField(max_length=255, default='Kanhaiya Khansare')
     role = models.CharField(max_length=255, default='QA Engineer · Software Tester')
     subtitle = models.CharField(max_length=255, default='Quality Assurance | Test Automation | API & Performance Testing')
     hero_description = models.TextField()
     email = models.EmailField(max_length=100, default='kkhansare@gmail.com')
     phone = models.CharField(max_length=30, default='+91 88988 87276')
     location = models.CharField(max_length=255, default='Mumbai, Maharashtra, India')
     profile_image = models.ImageField(upload_to='profiles/', blank=True, validators=[validate_upload_size])
     linkedin_url = models.URLField(blank=True)
     github_url = models.URLField(blank=True)
     experience_summary = models.CharField(max_length=255, default='6+ Years')
     experience_label = models.CharField(max_length=255, default='Quality Assurance Experience')
     availability = models.CharField(max_length=255, default='Open to QA opportunities')

     about_heading = models.CharField(max_length=255, default='Quality-focused testing, from planning to release')
     about_description = models.TextField()
     about_content = models.TextField()

     skills_heading = models.CharField(max_length=255, default='Tools and testing expertise')
     skills_description = models.TextField()
     experience_heading = models.CharField(max_length=255, default='Professional journey')
     experience_description = models.TextField()
     projects_heading = models.CharField(max_length=255, default='Testing projects and contributions')
     projects_description = models.TextField()
     education_heading = models.CharField(max_length=255, default='Academic background')
     contact_heading = models.CharField(max_length=255, default='Let’s connect')
     contact_description = models.TextField()
     website_url = models.URLField(blank=True, default='https://kanhaiya.pythonanywhere.com/')
     cv_file = models.FileField(
          upload_to='resumes/',
          blank=True,
          validators=[FileExtensionValidator(allowed_extensions=['pdf']), validate_pdf_upload],
          help_text='Upload the current CV as a PDF. This replaces the downloadable CV on the homepage.',
     )

     def save(self, *args, **kwargs):
          if not self.pk and PortfolioProfile.objects.exists():
               raise ValueError('Only one portfolio profile is allowed.')
          super().save(*args, **kwargs)

     def __str__(self):
          return self.name


class Highlight(models.Model):
     title = models.CharField(max_length=255)
     description = models.CharField(max_length=500)
     order = models.PositiveIntegerField(default=0)

     class Meta:
          ordering = ('order',)

     def __str__(self):
          return self.title


class SkillCategory(models.Model):
     title = models.CharField(max_length=255)
     skills = models.TextField(help_text='Separate skills with commas.')
     order = models.PositiveIntegerField(default=0)

     class Meta:
          ordering = ('order',)

     def __str__(self):
          return self.title


class Experience(models.Model):
     role = models.CharField(max_length=255)
     company = models.CharField(max_length=255)
     date_range = models.CharField(max_length=100)
     impact = models.CharField(max_length=255, blank=True)
     technologies = models.CharField(max_length=500, blank=True)
     responsibilities = models.TextField(help_text='Add one responsibility per line.')
     order = models.PositiveIntegerField(default=0)

     class Meta:
          ordering = ('order',)

     def __str__(self):
          return f'{self.role} - {self.company}'


class Education(models.Model):
     degree = models.CharField(max_length=255)
     institution = models.CharField(max_length=255)
     order = models.PositiveIntegerField(default=0)

     class Meta:
          ordering = ('order',)

     def __str__(self):
          return self.degree
