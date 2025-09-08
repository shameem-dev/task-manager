from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone



# Create your models here.

    
class Category(models.Model):
    name=models.CharField(max_length=20)
    description=models.TextField(max_length=200)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    



class Task(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField()
    complted=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    category=models.ForeignKey(Category, on_delete=models.CASCADE)
    priority=models.IntegerField(default=1, choices=[(1,"Low"), (2, "Medium"),(3,"High")])

    def __str__(self):
        return self.title
    
    
    class Meta:
        ordering =  ['complted','-created_at']

