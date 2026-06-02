from django.shortcuts import render
from .forms import SampleForm
# Create your views here.


def employeeRegistrationView(request):
    return render(request,'sharingApp/EmployeeRegistration.html')


def employeeDetailsView(request):
    employeeName = request.POST.get("employeeName")
    employeeId = request.POST.get("employeeId")
    phoneNumber = request.POST.get("phoneNumber")
    emailAddress = request.POST.get("email")
    address = request.POST.get("address")
    designation = request.POST.get("designation")
    employeeInfo = {
        "employeeName":employeeName,
        "employeeId":employeeId,
        "phoneNumber": phoneNumber,
        'emailAddress':emailAddress,
        "address" : address,
        'designation':designation,
    }

    return render(request,'sharingApp/EmployeeDetails.html',employeeInfo)




def sampleFormView(request):
    form = SampleForm()
    return render(request,'sharingApp/SampleForm.html',{"form":form})