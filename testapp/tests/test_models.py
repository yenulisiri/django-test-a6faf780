from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            a=5.0,
            b=3.0,
            operation='add',
            result=8.0  # The result should be pre-calculated or set by the serializer/view
        )
        self.assertEqual(calculation.a, 5.0)
        self.assertEqual(calculation.b, 3.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8.0)

    def test_model_string_representation(self):
        calculation = Calculation.objects.create(
            a=5.0,
            b=3.0,
            operation='add',
            result=8.0
        )
        self.assertEqual(str(calculation), "5.0 add 3.0 = 8.0")