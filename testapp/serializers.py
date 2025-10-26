from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    """
    Serializer for the Calculation model.
    """
    class Meta:
        model = Calculation
        fields = ['id', 'a', 'b', 'operation', 'result', 'timestamp']
        read_only_fields = ['id', 'result', 'timestamp']

    def validate(self, data):
        """
        Validate the input data.
        """
        a = data.get('a')
        b = data.get('b')
        operation = data.get('operation')

        if a is None or b is None or operation is None:
            raise serializers.ValidationError("a, b, and operation are required.")

        if operation == 'divide' and b == 0:
            raise serializers.ValidationError("Cannot divide by zero.")

        return data

    def create(self, validated_data):
        """
        Perform the calculation and save the result.
        """
        a = validated_data['a']
        b = validated_data['b']
        operation = validated_data['operation']

        if operation == 'add':
            result = a + b
        elif operation == 'subtract':
            result = a - b
        elif operation == 'multiply':
            result = a * b
        elif operation == 'divide':
            result = a / b
        else:
            raise serializers.ValidationError("Invalid operation.")

        validated_data['result'] = result
        return Calculation.objects.create(**validated_data)