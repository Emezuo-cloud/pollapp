from django import forms
from .models import *


class QuestionForm(forms.ModelForm):

    class Meta:
        model = Question
        fields = '__all__'

class ChoiceForm(forms.ModelForm):

    class Meta:
        model = Choice
        fields = ["question","choice_text"]

class ChoiceTextForm(forms.ModelForm):

    class Meta:
        model = Choice_Text
        fields = '__all__'
