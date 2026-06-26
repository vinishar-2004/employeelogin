from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import render

from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Admin,Employee
from .serializers import AdminRegisterSerializer, AdminLoginSerializer,EmployeeSerializer
from django.contrib.auth.hashers import check_password
from django.core.paginator import Paginator




class AdminView(APIView):

    # Registration
    def post(self, request):

        serializer = AdminRegisterSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Admin Registered Successfully"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    # Login
    def put(self, request):

        serializer = AdminLoginSerializer(data=request.data)

        if serializer.is_valid():

            username = serializer.validated_data["username"]
            password = serializer.validated_data["password"]

            try:
                admin = Admin.objects.get(username=username)

            except Admin.DoesNotExist:
                return Response(
                    {"error": "Invalid Username"},
                    status=status.HTTP_401_UNAUTHORIZED
                )

            if check_password(password, admin.password):

                refresh = RefreshToken.for_user(admin)

                return Response({
                    "message": "Login Successful",
                    "access": str(refresh.access_token),
                    "refresh": str(refresh)
                })

            return Response(
                {"error": "Invalid Password"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    




class EmployeeView(APIView):
    permission_classes = [IsAuthenticated]

    # Create Employee
    def post(self, request):
        serializer = EmployeeSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "message": "Employee Created Successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # Get All Employees
    def get(self, request):
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)

    # Update Employee
    def put(self, request, pk):
        try:
            employee = Employee.objects.get(pk=pk)
        except Employee.DoesNotExist:
            return Response(
                {"error": "Employee Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeSerializer(employee, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "message": "Employee Updated Successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # Delete Employee
    def delete(self, request, pk):
        try:
            employee = Employee.objects.get(pk=pk)
        except Employee.DoesNotExist:
            return Response(
                {"error": "Employee Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )

        employee.delete()

        return Response(
            {"message": "Employee Deleted Successfully"},
            status=status.HTTP_200_OK
        )


def employee_list(request):
    search = request.GET.get("search")

    if search:
        employee_queryset = Employee.objects.filter(name__icontains=search)
    else:
        employee_queryset = Employee.objects.all()

    paginator = Paginator(employee_queryset, 5)   # 5 employees per page

    page_number = request.GET.get("page")
    employees = paginator.get_page(page_number)

    return render(request, "employee_list.html", {
        "employees": employees,
        "search": search
    })