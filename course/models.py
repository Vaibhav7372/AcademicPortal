from django.db import models

# Create your models here.
class Course(models.Model):
    course_name = models.CharField(max_length=100)
    course_code = models.CharField(max_length=10 , unique=True)
    course_description = models.TextField()
    course_start_date = models.DateField()
    course_end_date = models.DateField()
    
    def __str__(self):
        return self.course_name
    
    
    