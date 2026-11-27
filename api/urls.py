from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.studentsView,name='students'), # handle GET, POST
    path('students/<int:pk>/', views.StudentDetailView), # handle GET, PUT, DELETE
    
    path('employees/',views.Employees.as_view()),
    path('employees/<int:pk>/', views.employeeDetail.as_view()),
]
