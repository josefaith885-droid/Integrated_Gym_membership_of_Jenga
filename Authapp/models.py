from django.db import models

# Create your models here.
class contact(models.Model):
    name=models.CharField(max_length=15)
    email=models.EmailField()
    pass1=models.CharField(max_length=25)
    description=models.TextField()

    def __str__(self):
        return self.email



class Enrollment(models.Model):
    FullName=models.CharField(max_length=25)
    Email=models.EmailField()
    Gender=models.CharField(max_length=25)
    DOB=models.CharField(max_length=12)
    SelectMembershipPlan=models.CharField(max_length=200)
    SelectTrainer=models.CharField(max_length=55)
    Reference=models.CharField(max_length=55)
    Address=models.TextField()
    def __str__(self):
        return self.FullName


class Trainer(models.Model):
    name=models.CharField(max_length=55)
    gender=models.CharField(max_length=25)
    phone=models.CharField(max_length=20)
    salary=models.IntegerField(55)
    def __str__(self):
        return self.name


class MembershipPlan(models.Model):
    name=models.CharField(max_length=55)
    price=models.IntegerField(55)
    def __str__(self):
        return str(self.price)