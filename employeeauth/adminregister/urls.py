from django.urls import path,include
from .views import AdminView, EmployeeView, employee_list

urlpatterns = [
    path('admin/register/', AdminView.as_view(), name='admin-register'),
    path('admin/login/', AdminView.as_view(), name='admin-login'),

    # Employee CRUD APIs
    path('employee/', EmployeeView.as_view(), name='employee-list-create'),
    path('employee/<int:pk>/', EmployeeView.as_view(), name='employee-update-delete'),
    path('employers/', employee_list, name='employee_list'),
]