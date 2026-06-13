from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm
# Create your views here.

def create_task(request):
    
    if request.method == 'POST':
        form = TaskForm(request.POST)
        
        if form.is_valid():
            form.save()
            
            return redirect('tasks')
        
    else:
        form = TaskForm()
        
    return render(request, 'create_task.html', {'form': form})


def task_list(request):
    
    tasks = Task.objects.all()
    
    return render(request, 'task_list.html', {'tasks': tasks})


def update_task(request, id):
    
    task = Task.objects.get(id=id)
    
    form = TaskForm(
        request.POST or None,
        instance=task
    )
    
    if form.is_valid():
        form.save()
        
        return redirect('tasks')
    
    return render(request, 'update_task.html', {'form': form})


def delete_task(request, id):
    
    task = Task.objects.get(id=id)
    
    task.delete()
    
    return redirect('tasks')