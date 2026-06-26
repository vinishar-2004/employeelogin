from django.urls import path
from .views import create_employee, employee_list, update_employee, delete_employee, employee_login

urlpatterns = [

    path('employees/create/',create_employee),

    path('employees/',employee_list),

    path('employees/update/<int:pk>/',update_employee),

    path('employees/delete/<int:pk>/',delete_employee),

    path('employee/login/',employee_login),
]