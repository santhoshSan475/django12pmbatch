from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import PassangerModel
from .forms import PassangerForm
# Create your views here.


def passangerView(request):
    passanger =  PassangerModel.objects.all()
    return render(request,'modelApp/PassangerTable.html',{"passanger":passanger})


def passangerCreateView(request):
    if(request.method == "POST"):
        formData = PassangerForm(request.POST)
        if(formData.is_valid()):
            formData.save()
            return redirect("pView")
        else:
            return HttpResponse("<h1>Invalid credentials</h1>")
    else:
        form = PassangerForm()
        return render(request,"modelApp/passangerForm.html",{"form":form})


def passangerUpdateView(request,id):
    passanger = PassangerModel.objects.get(id=id)
    if(request.method == "POST"):
        formData = PassangerForm(request.POST,instance=passanger)
        if(formData.is_valid()):
            formData.save()
            return redirect("pView")
        else:
            return HttpResponse("<h1>Invalid credentials</h1>")
    form = PassangerForm()
    return render(request, "modelApp/passangerForm.html", {"form": form})


def passangerDeleteView(request,id):
    passanger = PassangerModel.objects.get(id=id)
    passanger.delete()
    return redirect("pView")
