from django.shortcuts import render
from .models import Product
from .serializers import productSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Min,Max,Sum,Avg
from rest_framework.viewsets import ModelViewSet


# Create your views here.

# class ProductApiView(APIView):
    # new_product = Product(productName="remote control car",price="2000",quantity=2,color="red")
    # new_product.save()

    # def get(self,request):
        # pass
        # products = Product.objects.create(productName="sunscreen",price="800",quantity=2,color="white")
        # products.save()
        # return Response()
        # products = Product.objects.all()
        # serializer = productSerializer(products,many= True)
        # return Response(serializer.data)
        # products = Product.objects.first()
        # serializer = productSerializer(products)
        # products = Product.objects.last()
        # serializer = productSerializer(products)
        # products = Product.objects.all().order_by("productName")
        # serializer = productSerializer(products,many=True)
        # products = Product.objects.all().order_by("price")
        # serializer = productSerializer(products,many=True)
        # data = Product.objects.aggregate(Min("price"))
        # data = Product.objects.aggregate(Max("price"))
        # data = Product.objects.aggregate(Sum("price"))
        # data = Product.objects.filter(productName= "sunscreen")
        # serializer = productSerializer(data,many=True)
        #
        # data = Product.objects.filter(price__gte = 10000)
        # serializer = productSerializer(data,many=True)
        #
        # data = Product.objects.filter(price__range = (10000,50000))
        # serializer = productSerializer(data,many=True)
        # return Response(serializer.data)
        # data = Product.objects.all()

        # data = Product.objects.filter(productName__in = ["sunscreen","watch"])
        # serializer = productSerializer(data,many=True)
        # return Response(serializer.data)
        #
        # data = Product.objects.filter(productName__in = ["sunscreen","watch"])
        # serializer = productSerializer(data,many=True)
        # return Response(serializer.data)




class ProductApiView(ModelViewSet):
      queryset = Product.objects.all()
      serializer_class = productSerializer


def productDetails(request):
      return render(request,'ormApp/product.html')



