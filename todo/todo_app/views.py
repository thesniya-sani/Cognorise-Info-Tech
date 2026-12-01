from django.shortcuts import render,redirect,get_object_or_404
from django.views import View
from .models import Task1
# Create your views here.



def home(request):
    tasks=Task1.objects.all().order_by("-id")
    return render(request,'todo_app/home.html',{'tasks':tasks})

def add_task(request):
    if request.method=='POST':
        title=request.POST.get('title','').strip()
        if title:
            Task1.objects.create(title=title)
        return redirect('home')
    return render(request,'todo_app/task_form.html')


def complete_task(request,id):
    task=get_object_or_404(Task1,id=id)
    task.completed=True 
    task.save()
    return redirect('home')


def delete_task(request,id):
    task=get_object_or_404(Task1,id=id)
    task.delete()
    return redirect('home')