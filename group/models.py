from django.db import models
from django.conf import settings
# Create your models here.
class Group(models.Model):
    name = models.CharField(max_length= 100)
    members = models.ManyToManyField(settings.AUTH_USER_MODEL,through="Membership")
    def __str__(self):
        return self.name
    
class Membership(models.Model):
    group = models.ForeignKey(Group,on_delete=models.CASCADE)
    user=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    
class Expense(models.Model):
    group = models.ForeignKey(Group,on_delete=models.CASCADE)
    paid_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    description=models.CharField(max_length=200)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    def __str__(self):
        return self.description
class Split(models.Model):
    expense=models.ForeignKey(Expense,on_delete=models.CASCADE)
    user=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    share = models.DecimalField(max_digits=10,decimal_places=2)
    