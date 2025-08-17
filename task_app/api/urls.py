from django.urls import path
from . import views

urlpatterns = [
path('task/', views.TaskView.as_view(), name='task'),
path('task/<int:pk>/', views.TaskDetailView.as_view(), name='task_detail'),
path('project/', views.ProjectView.as_view(), name='project'),
]
