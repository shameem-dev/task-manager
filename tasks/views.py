from django.shortcuts import render,redirect,get_object_or_404
from .models import Task , User
from .forms import TaskForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q,Count


# Create your views here.
@login_required
def task_list(request):
    is_admin = request.user.groups.filter(name='Admins').exists()

    if is_admin:
        tasks= Task.objects.all()
    else:
        tasks= Task.objects.filter(user=request.user)

    status= request.GET.get('status')
    if status == 'completed':
        tasks=tasks.filter(complted=True)
    elif status == 'pending':
        tasks=tasks.filter(complted=False)
    q = request.GET.get("q")
    if q:
        tasks = tasks.filter(Q(title__icontains=q) | Q(description__icontains=q))
    context ={'tasks':tasks}

    

    return render(request, 'tasks/task_list.html', context)

@login_required
def task_create(request):
    if request.method == 'POST':
        form=TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.full_clean()
            form.save()
            messages.success(request, "task created")
            return redirect('/tasks/')
    else:
        form =TaskForm()

    return render(request,'tasks/task_form.html', {'form':form})
@login_required
def task_update(request,pk):
    is_admin = request.user.groups.filter(name='Admins').exists()

    if is_admin:
        task=get_object_or_404(Task, pk=pk)
    else:
        task = get_object_or_404(Task, pk=pk, user=request.user )

    if request.method == "POST":
        form=TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('/tasks/')
    else:
        form= TaskForm(instance=task )
    return render(request, 'tasks/task_form.html',{'form':form})

@login_required 
def task_delete(request, pk):
    is_admin =request.user.groups.filter(name='Admins').exists()

    if is_admin:
        task=get_object_or_404(Task, pk=pk)
    else:
        task= get_object_or_404(Task, pk=pk,user=request.user)
    

    if request.method == 'POST':
        task.delete()
        messages.warning(request, "worng things - lastly deleted the items")
        return redirect('/tasks/')
    return render(request, 'tasks/task_delete.html', {'task':task})

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            User = form.save()
            login(request=request, user=User)
            return redirect('/tasks/')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form':form})


@login_required
def admin_dashboard(request):
    is_admin = request.user.groups.filter(name='Admins').exists()
    
    if not is_admin:
        return render(request, 'tasks/not_verify.html')
    
    total_users= User.objects.count()
    total_tasks = Task.objects.count()
    completed_task=  Task.objects.filter(complted=True).count()
    pending_task= Task.objects.filter(complted=False).count()

    context = {
        'total_users':total_users,
        'total_tasks':total_tasks,
        'completed_task':completed_task,
        'pending_task':pending_task

    }
    
    return render(request, 'tasks/admin.html', context)









    
        

   
         


    


