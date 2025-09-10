from datetime import datetime
from django.db import models
# From https://docs.djangoproject.com/en/5.1/topics/i18n/timezones/ by Django Software Foundation, 2024-09-30
# Changed models to fix runtime error
from django.utils import timezone

class MultipleChoiceQuestion(models.Model):
    question_text = models.CharField(max_length=200)    # Store the question in a char field in the database
    pub_date = models.DateTimeField("date published", default=timezone.now)   # Store the published date in a datetime field in the database

class MultipleChoiceOption(models.Model):
    question = models.ForeignKey(MultipleChoiceQuestion, on_delete=models.CASCADE)  # All multiple choice options belong to a multiple choice question
    choice_text = models.CharField(max_length=200)  # Store the text for this option in the database
    votes = models.IntegerField(default=0)          # Store the amount of votes this choice has received

class Comment(models.Model):
    username = models.CharField(max_length=32) # Store the username in a char field in the database
    created_at = models.DateTimeField("date created", default=timezone.now) # Store the created date in a datetime field in the database
    content = models.TextField() # Store the content in a text field in the database
    question = models.ForeignKey(MultipleChoiceQuestion, on_delete=models.CASCADE) # All comments belong to a multiple choice question