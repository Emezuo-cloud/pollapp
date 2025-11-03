from django.shortcuts import render,get_object_or_404
from .models import *

# Create your views here.
def Home(request):
    latest_question = Question.objects.order_by('-pub_date')
    votes = Choice.objects.all()
    
    context ={
        'latest_question' : latest_question,
        'votes': votes,
    }
    return render(request,'home/index.html', context)

def detail(request, id):
    question = get_object_or_404(Question,pk=id)
    context = {
        'question': question
    }
    return render(request,'home/detail.html', context)