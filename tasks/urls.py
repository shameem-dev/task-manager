from django.urls import path
from . import views
from .api_views import task_list_api

urlpatterns = [
    path('tasks/', views.task_list, name='task_list'),
    path('tasks/new/', views.task_create, name='task_create' ),
    path('tasks/<int:pk>/edit/', views.task_update, name='task_update'),
    path('tasks/<int:pk>/delete/', views.task_delete, name='task_delete'),
    path('dashboard/', views.admin_dashboard, name='dashboard'),
    path('api/tasks/', task_list_api, name='api-task-list'),

]