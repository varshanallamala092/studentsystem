from django.db import models
#from student.models import .....

class student(models.Model):
    #student_id = models.AutoField(primary_key=True)
    student_id = models.CharField(max_length=0, primary_key=True)
    name = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=20)
    # course = models.ForeignKey(Course)

    def __str__(self):
        return self.name
