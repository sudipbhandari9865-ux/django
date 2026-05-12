from django.db import models

# Create your models here.

"""
CharField()
TextField()
IntegerField()
FloatField()
BooleanField()
DateField()
ImageField()
"""

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    quantity = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


# class Student(models.Model):
#     name=models.CharField(max_length=100)
#     student_class=models.CharField(max_length=100)
#     roll=models.IntegerField()
#     address=models.TextField()

    # def __str__(self):
    #     return self.name

    

