from django.db import models
'''
charfieid()
textdield()
integerfield()
floatfield()
booleanfield()
datafield()
imagefield()
'''
# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    marks = models.IntegerField()
    city= models.CharField(max_length=100,blank=True,null=True)


    def __str__(self):
        return self.name
    

