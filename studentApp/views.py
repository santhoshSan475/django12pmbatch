from django.shortcuts import render
from .models import StudentModel
from django.http import JsonResponse
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .serializers import studentSerializer

# Create your views here.

@api_view(["GET","POST"])
def studentApiView(request):
    if request.method == "GET":
        student = StudentModel.objects.all()
        serializer = studentSerializer(student,many=True)
        return Response(serializer.data,status = status.HTTP_200_OK)

    elif request.method == "POST":
        serializer = studentSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)




@api_view(["GET","PUT","DELETE"])
def studentApiUpdateView(request,id):
    if request.method == "GET":
       student = StudentModel.objects.get(id=id)
       serializer = studentSerializer(student)
       return Response(serializer.data,status=status.HTTP_302_FOUND)

    elif request.method == "PUT":
        student = StudentModel.objects.get(id=id)
        serializer = studentSerializer(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        student = StudentModel.objects.get(id=id)
        student.delete()
        return Response(status=status.HTTP_410_GONE)
