from django.shortcuts import render,get_object_or_404, redirect
from .models import *
from .forms import *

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

def add_question(request):
    if request.method == 'POST':
        form = QuestionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_choices')
        else:
            form = QuestionForm(request.POST)
    else:
        form = QuestionForm(request.POST)

    context ={
        "form": form,
    }
    return render(request, "forms/add_Question.html", context)

def add_choices(request):
    if request.method == 'POST':
        form = ChoiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('Home')
        else:
            form = ChoiceForm(request.POST)
    else:
        form = ChoiceForm(request.POST)

    if request.method == 'POST':
        textform = ChoiceTextForm(request.POST)
        if textform.is_valid():
            textform.save()
            return textform
        else:
            textform = ChoiceTextForm(request.POST)
    else:
        textform = ChoiceTextForm(request.POST)
    context ={
        "form": form,
        "textform": textform,
    }
    return render(request, "forms/add_Choices.html", context)
