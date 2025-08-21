from django.db import models
class Person(models.Model):
    name = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)
    mother_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=[('Male','Male'),('Female','Female'),('Other','Other')])
    date_of_birth = models.DateField(null=True, blank=True)
    age = models.PositiveIntegerField()
    phone_number = models.CharField(max_length=15)
    pincode = models.CharField(max_length=6)
    village = models.CharField(max_length=100, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    state = models.CharField(max_length=100, blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)
    address = models.TextField(max_length=300)
    photo = models.ImageField(upload_to='photos/')

def __str__(self):
    return self.name
class Meta:
    verbose_name = 'Person'
    verbose_name_plural = 'People'
    