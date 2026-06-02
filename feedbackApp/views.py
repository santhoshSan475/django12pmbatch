from django.shortcuts import render
from .models import Feedback
from .serializers import FeedbackSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from django.http import Http404
from rest_framework import mixins
from rest_framework import generics
from rest_framework import viewsets
from .pagination import CustomPagination,LimitOffsetClass
from .filters import CustomFilters
from rest_framework.filters import SearchFilter,OrderingFilter


# Create your views here.

#
# class FeedbackApiView(APIView):
#     def get(self,request):
#         feedback = Feedback.objects.all()
#         serializer = FeedbackSerializer(feedback,many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)
#
#
#     def post(self,request):
#         serializer = FeedbackSerializer(data = request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
#
#
#
# class FeedbackMoreInfoView(APIView):
#     def get_object(self,id):
#          try:
#              return Feedback.objects.get(id=id)
#          except:
#              raise Http404
#
#     def get(self,request,id):
#         feedback = self.get_object(id=id)
#         serializer = FeedbackSerializer(feedback)
#         return Response(serializer.data,status=status.HTTP_302_FOUND)
#
#
#     def put(self,request,id):
#         feedback = self.get_object(id=id)
#         serializer = FeedbackSerializer(feedback,data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
#
#
#     def delete(self,request,id):
#         feedback = self.get_object(id=id)
#         feedback.delete()
#         return Response(status=status.HTTP_410_GONE)
#
#
#     def patch(self,request,id):
#         feedback = self.get_object(id=id)
#         serializer = FeedbackSerializer(feedback,data=request.data,partial=True)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)




#Mixins
#
# class FeedbackApiView(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
#     queryset = Feedback.objects.all()
#     serializer_class = FeedbackSerializer
#     def get(self,request):
#         return self.list(request)
#
#     def post(self,request):
#         return self.create(request)
#
#
#
#
#
# class FeedbackMoreInfoView(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
#     queryset = Feedback.objects.all()
#     serializer_class = FeedbackSerializer
#     def get(self,request,pk):
#         return self.retrieve(request,pk)
#
#
#     def put(self,request,pk):
#         return self.update(request,pk)
#
#     def delete(self,request,pk):
#         return self.destroy(request,pk)



#
# class FeedBackGenericView(generics.ListCreateAPIView):
#     queryset = Feedback.objects.all()
#     serializer_class = FeedbackSerializer
#
#
# class FeedBackGenericAdvanceView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Feedback.objects.all()
#     serializer_class = FeedbackSerializer
#     lookup_field = "pk"


#
# class FeedbackViewSetView(viewsets.ViewSet):
#     def list(self,request):
#         queryset = Feedback.objects.all()
#         serializer = FeedbackSerializer(queryset,many=True)
#         return Response(serializer.data)
#
#
#     def create(self,request):
#         serializer = FeedbackSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors)
#
#
#     def retrieve(self,request,pk=None):
#         queryset = Feedback.objects.get(pk=pk)
#         serializer = FeedbackSerializer(queryset)
#         return Response(serializer.data)
#
#
#     def update(self,request,pk=None):
#         queryset = Feedback.objects.get(pk=pk)
#         serializer = FeedbackSerializer(queryset,data = request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors)
#
#
#     def partial_update(self,request,pk=None):
#         queryset = Feedback.objects.get(pk=pk)
#         serializer = FeedbackSerializer(queryset,data = request.data,partial=True)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors)
#
#     def destroy(self,request,pk=None):
#         queryset = Feedback.objects.get(pk=pk)
#         queryset.delete()
#         return Response(status=status.HTTP_410_GONE)
#


class FeedbackViewSetView(viewsets.ModelViewSet):
    queryset = Feedback.objects.all()
    serializer_class = FeedbackSerializer
    # pagination_class = CustomPagination
    # pagination_class = LimitOffsetClass
    # filterset_fields = ["department"]
    # filterset_class = CustomFilters
    # filter_backends = [SearchFilter,OrderingFilter]
    # search_fields = ["message"]
    # ordering_fields = ["id"]


