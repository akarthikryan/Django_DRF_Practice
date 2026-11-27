from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('employees', views.EmployeeViewset) # We use basename = 'employee' for viewsets.ViewSet


urlpatterns = [
    path('students/', views.studentsView,name='students'), # handle GET, POST
    path('students/<int:pk>/', views.StudentDetailView), # handle GET, PUT, DELETE
    
    # Class based views URLs
    # path('employees/',views.Employees.as_view()),
    # path('employees/<int:pk>/', views.employeeDetail.as_view()),
    path('', include(router.urls))
]
