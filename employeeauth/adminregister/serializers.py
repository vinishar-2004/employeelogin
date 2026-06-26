from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import Admin, Employee


class AdminRegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = Admin
        fields = "__all__"

    def create(self, validated_data):
        validated_data["password"] = make_password(validated_data["password"])
        return Admin.objects.create(**validated_data)


class AdminLoginSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=100)
    password = serializers.CharField(max_length=255)


class EmployeeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Employee
        fields = "__all__"

    def create(self, validated_data):
        validated_data["password"] = make_password(validated_data["password"])
        return Employee.objects.create(**validated_data)