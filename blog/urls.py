from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.add_blog, name='add'),
    path('view/<int:pk>/', views.view_blog, name='view'),
    path('edit/<int:pk>/', views.edit_blog, name='edit'),
    path('delete/<int:pk>/', views.delete_blog, name='delete'),
]
