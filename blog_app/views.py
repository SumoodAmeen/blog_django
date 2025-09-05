from django.shortcuts import render
from rest_framework import generics
from rest_framework.response import Response
from .serializers import BlogSerializer
from .models import BlogModel
from .paginations import CustomPagination
from rest_framework.permissions import IsAuthenticated

# Create your views here.

class BlogView(generics.ListAPIView):

    queryset = BlogModel.objects.all()
    serializer_class = BlogSerializer
    pagination_class = CustomPagination

class BlogDetailView(generics.RetrieveAPIView):
    queryset = BlogModel.objects.all()
    serializer_class = BlogSerializer
    lookup_field = 'pk'

class BlogCreate(generics.ListCreateAPIView):

    queryset = BlogModel.objects.all()
    serializer_class = BlogSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class MyBlog(generics.ListAPIView):

    serializer_class = BlogSerializer
    pagination_class = CustomPagination
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return BlogModel.objects.filter(user=user)
class BlogManage(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = BlogSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'pk'

    def get_queryset(self):
        user = self.request.user
        return BlogModel.objects.filter(user=user)

class MyBlogView(generics.ListAPIView):
    serializer_class = BlogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return BlogModel.objects.filter(user=self.request.user)



