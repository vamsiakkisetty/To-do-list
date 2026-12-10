from django.shortcuts import render,redirect,get_object_or_404
from .models import task
def form(request):
    if request.method =="POST":
        a=request.POST["task"]
        b=request.POST["des"]
        c=request.POST["tim"]
        task.objects.create(a=a,b=b,c=c)
    return redirect('data')
def data(request):
    o=task.objects.all()
    v={'task':o}
    return render(request,'taskform.html',v)
def update(request, id):
    u = get_object_or_404(task, id=id)
    if request.method == "POST":
        u.a = request.POST.get('task')
        u.b = request.POST.get('des')
        u.c = request.POST.get('tim')
        u.save()
        return redirect('data')
    return render(request, 'update.html', {'u': u})
def delete(request,id):
    o=get_object_or_404(task,id=id)
    if request.method =="POST":
        o.delete()
    return redirect('data')

