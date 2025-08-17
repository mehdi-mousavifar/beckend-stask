from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from ..models import Task, Project
from .serializers import TaskSerializer, ProjectSerializer
from django.db.models import Count, Q

# Add these constants for status filtering
TASK_STATUS_CHOICES = ['pending', 'in_progress', 'completed']

class TaskView(APIView):
    def get(self, request, format=None):
        # Get query parameters
        project_id = request.query_params.get('project_id')
        status_filter = request.query_params.get('status-tasks')
        
        tasks = Task.objects.all()
        
        # Apply project filter if provided
        if project_id:
            tasks = tasks.filter(project_id=project_id)
            
        # Apply status filter if provided and valid
        if status_filter and status_filter in TASK_STATUS_CHOICES:
            tasks = tasks.filter(status=status_filter)
        elif status_filter:
            return Response(
                    {"error": f"Invalid status. Allowed values: {', '.join(TASK_STATUS_CHOICES)}"},
                    status=status.HTTP_400_BAD_REQUEST
                )
        
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)
    
    # ... rest of TaskView remains unchanged ...
    
    def post(self, request, format=None):
        # Existing POST implementation
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
    


# Rest of your views remain unchanged
class TaskDetailView(APIView):
    def get(self, request, pk):
        try:
            task = Task.objects.get(pk=pk)
            # Add counts for single task view
            if task.project:
                task.project_tasks_number = task.project.tasks.count()
                task.project_completed_tasks_number = task.project.tasks.filter(completed=True).count()
            else:
                task.project_tasks_number = 0
                task.project_completed_tasks_number = 0
            
            serializer = TaskSerializer(task)
            return Response(serializer.data)
        except Task.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
    
    def put(self, request, pk):
        task = Task.objects.get(pk=pk)
        serializer = TaskSerializer(task, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    
    def delete(self, request, pk):
        task = Task.objects.get(pk=pk)
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class ProjectView(APIView):
    def get(self, request, format=None):
        # Optimized query with annotations
        projects = Project.objects.annotate(
            tasks_number=Count('tasks'),
            completed_tasks_number=Count('tasks', filter=Q(tasks__completed=True))
        ).all()
        
        serializer = ProjectSerializer(projects, many=True)
        return Response(serializer.data)
    
    def post(self, request, format=None):
        serializer = ProjectSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)