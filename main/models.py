from django.db import models
from django.utils import timezone
import datetime
# Create your models here.
class Question(models.Model):
    question_text = models.CharField(max_length=50)
    pub_date = models.DateField('date published', auto_now_add=True)

    def __str__(self):
        return self.question_text
    
    # def date_published(self):
    #     recent =  self.pub_date >= timezone.now() - datetime.timedelta(days=1)
    #     return recent


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.ManyToManyField('Choice_Text')
    vote = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.choice_text

class Choice_Text(models.Model):
    text = models.CharField(max_length=200)

