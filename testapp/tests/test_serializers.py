from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data_add(self):
        data = {'a': 5.25, 'b': 3.75, 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        serializer.save()
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 9.0)

    def test_serializer_valid_data_subtract(self):
        data = {'a': 10.5, 'b': 3.2, 'operation': 'subtract'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        serializer.save()
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 7.3)
        
    def test_serializer_valid_data_multiply(self):
        data = {'a': 5.5, 'b': 2.0, 'operation': 'multiply'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        serializer.save()
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 11.0)

    def test_serializer_valid_data_divide(self):
        data = {'a': 10.0, 'b': 2.5, 'operation': 'divide'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        serializer.save()
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 4.0)

    def test_serializer_invalid_data_divide_by_zero(self):
        data = {'a': 10.0, 'b': 0.0, 'operation': 'divide'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)  # Use correct key for serializer errors
        self.assertEqual(serializer.errors['non_field_errors'][0], "Cannot divide by zero.")
        self.assertEqual(Calculation.objects.count(), 0)

    def test_serializer_invalid_data_missing_field(self):
        data = {'a': 10.0, 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], "a, b, and operation are required.")
        self.assertEqual(Calculation.objects.count(), 0)
    
    def test_serializer_invalid_data_invalid_operation(self):
        data = {'a': 10.0, 'b': 5.0, 'operation': 'invalid'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], "Invalid operation.")
        self.assertEqual(Calculation.objects.count(), 0)