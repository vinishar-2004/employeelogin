from rest_framework import serializers
from .models import Employee
import re   

class EmployeeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Employee
        fields = '__all__'

    def validate_email(self,value):
        email_pattern = r'^[a-zA-Z0-9._%+-]+@@gmail\.com$'
        if not re.match(email_pattern, value):
            raise serializers.ValidationError("Invalid email format. Please use a valid Gmail address.")
        return value