from django.shortcuts import render,redirect
from django.http import HttpResponse

# Create your views here.


def welcomeScript(request):
    return HttpResponse('welcome to django framework class')


def samplePage(request):
    return HttpResponse("<h1>This is sample Page</h1>")


#
# def samplePage(request):
#     text = "<h1>This is sample Page</h1>"
#     return HttpResponse(text)
#



# def samplePage(request):
#     text = """
#        <h1>Student Details</h1>
#        <h4>Name : Naresh</h4>
#        <h4>Course : Python fullstack</h4>
#     """
#     return HttpResponse(text)



#
# def StudentInfo(request,name):
#     text = f"""
#        <h1>Student Details</h1>
#        <h4>Name : {name}</h4>
#        <h4>Course : Python fullstack</h4>
#     """
#     return HttpResponse(text)




# def StudentInfo(request,name,course):
#     text = f"""
#        <h1>Student Details</h1>
#        <h4>Name : {name}</h4>
#        <h4>Course : {course}</h4>
#     """
#     return HttpResponse(text)


def StudentInfo(request,name,course,age):
    text = f"""
       <h1>Student Details</h1>
       <h4>Name : {name}</h4>
       <h4>Age : {age}</h4>
       <h4>Course : {course}</h4>
    """
    return HttpResponse(text)



#
# def homePage(request):
#     return redirect("/simpleApp/about/")


def homePage(request,name):
    return redirect("about-page",name=name)

def aboutPage(request,name):
    return HttpResponse(f"Hello, This is {name}")
#
# def indexPage(request):
#     return render(request,'simpleApp/index.html',context={"name":"santhosh","title":"Index Page document"})
#

# def indexPage(request):
#     name = "santhosh"
#     title = 'Index Page'
#     return render(request,'simpleApp/index.html',context={"name":name,"title":title})
#


def indexPage(request):
    data = {
        "name" : "Iron Man",
        "title" : 'Index Page',
    }
    return render(request,'simpleApp/index.html',{"data":data})





