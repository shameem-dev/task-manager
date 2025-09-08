from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from .models import Task, Category
from rest_framework import status

# Create your tests here.


class TestApiTests(APITestCase):
    def setUp(self):
        
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.category = Category.objects.create(name='Test Category', user=self.user)
        self.task = Task.objects.create(
            user=self.user, 
            title='Test Task', 
            category=self.category  # Provide category here
        )
    
    def test_get_tasks_authenticated(self):
        self.client.force_authenticate(user=self.user)
        response=self.client.get('/api/tasks/')
        self.assertEqual(len(response.data), 1)

    def test_get_tasks_unauthenticated(self):
        response=self.client.get('/api/tasks/')
        print(response.status_code,  status.HTTP_403_FORBIDDEN) #for testing
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

   

