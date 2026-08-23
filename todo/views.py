from django.shortcuts import render, redirect, get_list_or_404,get_object_or_404
from django.http import HttpResponse
from .models import Task
from .forms import TaskForm


# Create your views here.
def task_list(request):
    task = Task.objects.all().order_by('created_at')
    return render(request, 'todo/task_list.html', {"task": task})

#Now we have to create a task
def task_create(request):
    if request.method== "POST":
        form=TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form=TaskForm()
    return render(request,'todo/task_create.html',{"form":form}) 
#Now we have to update our task 
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('task_list')

    else:
        form = TaskForm(instance=task)

    return render(request, 'todo/task_update.html', {"form": form})
#Now we have to apply the delete function in the following

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        task.delete()
        return redirect('task_list')

    return render(request, 'todo/task_delete.html', {'task': task})