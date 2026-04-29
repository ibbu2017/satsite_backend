from django.db import models
from django.contrib.postgres.fields import ArrayField
# Create your models here.

class Tag(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Question(models.Model):
    tag = models.ManyToManyField(Tag)
    question = models.TextField()
    choices = ArrayField(models.CharField(max_length=100), size=4)
    answer = models.CharField(max_length=100)

    def __str__(self):
        return f'Question ID: {self.id}'
       
