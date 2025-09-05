from django.urls import path
from . import views

urlpatterns = [
    path('', views.BlogView.as_view()),
    path('details/<int:pk>/', views.BlogDetailView.as_view()),
    path('create/', views.BlogCreate.as_view()),
    path('my_blogs/', views.MyBlog.as_view()),
    path('manage/<int:pk>/', views.BlogManage.as_view()),
    path('my/', views.MyBlogView.as_view()),


]