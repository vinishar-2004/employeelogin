
from django.shortcuts import render

# Create your views here.
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.hashers import make_password
from rest_framework.decorators import api_view
from rest_framework.response import Response


from django.contrib.auth.hashers import check_password
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Employee
from .utils import generate_hash
from rest_framework.permissions import IsAdminUser
from rest_framework.decorators import permission_classes
from .serializers import EmployeeSerializer


#login api

@api_view(['POST'])
def employee_login(request):

    employee_id_hash = generate_hash(
        request.data['employee_id']
    )

    email_hash = generate_hash(
        request.data['email']
    )

    try:
        employee = Employee.objects.get(
            employee_id_hash=employee_id_hash,
            email_hash=email_hash
        )

    except Employee.DoesNotExist:

        return Response(
            {"error":"Invalid Credentials"},
            status=401
        )

    if not check_password(
        request.data['password'],
        employee.password
    ):

        return Response(
            {"error":"Invalid Credentials"},
            status=401
        )

    refresh = RefreshToken()

    return Response({

        "message":"Login Success",

        "access": str(
            refresh.access_token
        ),

        "refresh": str(
            refresh
        )
    })


# admin actions
@api_view(['POST'])
@permission_classes([IsAdminUser])

def create_employee(request):

    employee = Employee.objects.create(

        employee_id_hash=generate_hash(
            request.data['employee_id']
        ),

        email_hash=generate_hash(
            request.data['email']
        ),

        name=request.data['name'],

        department=request.data['department'],

        password=make_password(
            request.data['password']
        )
    )

    return Response({
        "message":"Employee Created"
    })

@api_view(['GET'])
@permission_classes([IsAdminUser])

def employee_list(request):

    employees = Employee.objects.all()

    serializer = EmployeeSerializer(
        employees,
        many=True
    )

    return Response(serializer.data)

@api_view(['PUT'])
@permission_classes([IsAdminUser])

def update_employee(request, pk):

    employee = Employee.objects.get(id=pk)

    employee.name = request.data['name']
    employee.department = request.data['department']

    employee.save()

    return Response({
        "message":"Updated"
    })

@api_view(['DELETE'])
@permission_classes([IsAdminUser])

def delete_employee(request, pk):

    employee = Employee.objects.get(id=pk)

    employee.delete()

    return Response({
        "message":"Deleted"
    })

@api_view(['POST'])
def register_employee(request):

    employee_id_hash = generate_hash(
        request.data['employee_id']
    )

    email_hash = generate_hash(
        request.data['email']
    )

    employee = Employee.objects.create(
        employee_id_hash=employee_id_hash,
        email_hash=email_hash,
        name=request.data['name'],
        department=request.data['department'],
        password=make_password(
            request.data['password']
        )
    )

    return Response({
        "message": "Employee Registered"
    })
