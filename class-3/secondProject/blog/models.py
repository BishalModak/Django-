from django.db import models

# Create your models here.

class Post(models.Model):   #here Model is in build function
    title = models.CharField(max_length=200,blank=True,null=True)
    code = models.CharField(max_length=100,unique=True)
    content = models.TextField()
    created_At = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    class Meta:
        ordering = ['-created_At'] #for showing descending order

class Category(models.Model):
    name = models.CharField(max_length=200,null=True,blank=True)
    description = models.TextField(blank=True,null=True)

    def __str__(self):
        return self.name