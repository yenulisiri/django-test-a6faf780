from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)

    def test_calculation_api_view_post_add_positive(self):
        url = reverse('calculation-list')
        data = {'a': 5.25, 'b': 3.75, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['a'], 5.25)
        self.assertEqual(response.data['b'], 3.75)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['result'], 9.0)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_calculation_api_view_post_add_negative_and_zero(self):
        url = reverse('calculation-list')
        data = {'a': -10.5, 'b': 2.5, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -8.0)

        data = {'a': 7.0, 'b': 0.0, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 7.0)

    def test_calculation_api_view_post_add_invalid_operand_type(self):
        url = reverse('calculation-list')
        data = {'a': 'abc', 'b': 10.0, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('a', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculation_api_view_post_add_missing_operands(self):
        url = reverse('calculation-list')
        data = {'a': 5.0, 'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('b', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

        data = {'operation': 'add'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('a', response.data)
        self.assertIn('b', response.data)
        self.assertEqual(Calculation.objects.count(), 0)
        
    def test_calculation_api_view_get(self):
        Calculation.objects.create(a=5.0, b=3.0, operation='add', result=8.0)
        url = reverse('calculation-list')
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['a'], 5.0)
        self.assertEqual(response.data[0]['b'], 3.0)
        self.assertEqual(response.data[0]['operation'], 'add')
        self.assertEqual(response.data[0]['result'], 8.0)

    def test_calculation_detail_api_view_get(self):
        calculation = Calculation.objects.create(a=5.0, b=3.0, operation='add', result=8.0)
        url = reverse('calculation-detail', args=[calculation.pk])
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['a'], 5.0)
        self.assertEqual(response.data['b'], 3.0)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['result'], 8.0)

    def test_calculation_detail_api_view_put(self):
        calculation = Calculation.objects.create(a=5.0, b=3.0, operation='add', result=8.0)
        url = reverse('calculation-detail', args=[calculation.pk])
        data = {'a': 10.0, 'b': 2.0, 'operation': 'subtract'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['a'], 10.0)
        self.assertEqual(response.data['b'], 2.0)
        self.assertEqual(response.data['operation'], 'subtract')
        self.assertNotEqual(response.data['result'], 8.0)

        updated_calculation = Calculation.objects.get(pk=calculation.pk)
        self.assertEqual(updated_calculation.result, 8.0)  #Important, result should be calculated from serializer
    
    def test_calculation_detail_api_view_put_invalid_data(self):
        calculation = Calculation.objects.create(a=5.0, b=3.0, operation='add', result=8.0)
        url = reverse('calculation-detail', args=[calculation.pk])
        data = {'a': 10.0, 'b': 0.0, 'operation': 'divide'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)

    def test_calculation_detail_api_view_delete(self):
        calculation = Calculation.objects.create(a=5.0, b=3.0, operation='add', result=8.0)
        url = reverse('calculation-detail', args=[calculation.pk])
        response = self.client.delete(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)