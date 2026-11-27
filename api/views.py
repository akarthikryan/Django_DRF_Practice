from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from students.models import Student
from employees.models import Employee
from . serializers import studentSerializer, employeeSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework import mixins, generics, viewsets
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
# def studentsView(request):
#      students = Student.objects.all()
#      #Manually Serializing the querset
#      students_list = list(students.values())
#      return JsonResponse(students_list, safe=False)


@api_view(['GET', 'POST'])
def studentsView(request):
     if request.method == 'GET':
          students = Student.objects.all()
          serializer = studentSerializer(students, many=True)
          return Response(serializer.data, status=status.HTTP_200_OK)
     elif request.method == 'POST':
          serializer = studentSerializer(data=request.data)
          if serializer.is_valid():
               serializer.save()
               return Response(serializer.data, status=status.HTTP_201_CREATED)
          return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
     
@api_view(['GET','PUT','DELETE'])    
def StudentDetailView(request, pk):
     student = get_object_or_404(Student, pk=pk)
     if request.method == 'GET':
          serializer = studentSerializer(student)
          return Response(serializer.data, status=status.HTTP_200_OK)
     elif request.method == 'PUT':
          serializer = studentSerializer(student, data=request.data)
          if serializer.is_valid():
               serializer.save()
               return Response(serializer.data, status=status.HTTP_200_OK)
          else:
               return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
     elif request.method == 'DELETE':
          student.delete()
          return Response(status=status.HTTP_204_NO_CONTENT)
     
     
#APIView     
# class Employees(APIView):
#      def get(self, request):
#           employees = Employee.objects.all()
#           serializer = employeeSerializer(employees, many=True)
#           return Response(serializer.data, status=status.HTTP_200_OK)
     
#      def post(self, request):
#           serializer = employeeSerializer(data=request.data)
#           if serializer.is_valid():
#                serializer.save()
#                return Response(serializer.data, status=status.HTTP_201_CREATED)
#           return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
     
# class employeeDetail(APIView):
#      def get_object(self, pk):
#           return get_object_or_404(Employee, pk=pk)
     
#      def get(self, request, pk):
#           employee = self.get_object(pk)
#           serializer = employeeSerializer(employee)
#           return Response(serializer.data, status=status.HTTP_200_OK)
     
#      def put(self, request, pk):
#           employee = self.get_object(pk)
#           serializer = employeeSerializer(employee, data=request.data)
#           if serializer.is_valid():
#                serializer.save()
#                return Response(serializer.data, status=status.HTTP_200_OK)
#           return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)
     
#      def delete(self, request, pk):
#           employee = self.get_object(pk)
#           employee.save()
#           return Response(status=status.HTTP_204_NO_CONTENT)
     
     
# Mixins
# class Employees(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
#      queryset = Employee.objects.all()
#      serializer_class = employeeSerializer
     
#      def get(self, request):
#           return self.list(request)
     
#      def post(self, request):
#           return self.create(request)
     
     
# class employeeDetail(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
#      queryset = Employee.objects.all()
#      serializer_class = employeeSerializer
     
#      def get(self, request, pk):
#           return self.retrieve(request, pk)
     
#      def put(self, request, pk):
#           return self.update(request, pk)
     
#      def delete(self, request, pk):
#           return self.destroy(request, pk)


# GENERICS
# class Employees(generics.ListCreateAPIView):
#      queryset = Employee.objects.all()
#      serializer_class = employeeSerializer
     
     
# class employeeDetail(generics.RetrieveUpdateDestroyAPIView):
#       queryset = Employee.objects.all()
#       serializer_class = employeeSerializer
#       lookup_field = 'pk' # used identify the data which data needs to fetch

# Viewset
# class EmployeeViewset(viewsets.ViewSet):
#      def list(self, request):
#           employees = Employee.objects.all()
#           serializer = employeeSerializer(employees, many=True)
#           return Response(serializer.data)
     
#      def create(self, request):
#           serializer = employeeSerializer(data = request.data)
#           if serializer.is_valid():
#                serializer.save()
#                return Response(serializer.data, status=status.HTTP_201_CREATED)
#           return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
     
#      def retrieve(self, request, pk):
#           employee = get_object_or_404(Employee, pk=pk)
#           serializer = employeeSerializer(employee)
#           return Response(serializer.data, status=status.HTTP_200_OK)
     
#      def update(self, request, pk):
#           employee = get_object_or_404(Employee, pk=pk)
#           serializer = employeeSerializer(employee, data=request.data)
#           if serializer.is_valid():
#                serializer.save()
#                return Response(serializer.data, status=status.HTTP_200_OK)
#           return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)

class EmployeeViewset(viewsets.ModelViewSet):
     queryset = Employee.objects.all()
     serializer_class = employeeSerializer
     filterset_fields = ['designation']
     filter_backends = [SearchFilter, DjangoFilterBackend]
     search_fields = ['emp_name']