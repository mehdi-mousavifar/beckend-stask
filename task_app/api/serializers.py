from rest_framework import serializers
from ..models import Task , Project

class TaskSerializer(serializers.ModelSerializer):
    project_title = serializers.CharField(source='project.title', read_only=True)
    class Meta:
        model = Task
        fields = ['id','title', 'description', 'status', 'priority', 
                 'created_at', 'due_date', 'project', 'project_title', 
                 'project_id', 'completed']
        read_only_fields = ['id', 'created_at']

class ProjectSerializer(serializers.ModelSerializer):
    tasks_number = serializers.SerializerMethodField()
    completed_tasks_number = serializers.SerializerMethodField()

    def get_tasks_number(self, obj):
        return obj.tasks.count()

    def get_completed_tasks_number(self, obj):
        return obj.tasks.filter(completed=True).count()

    class Meta:
        model = Project
        fields = [
            'id', 'title', 'description', 'created_at', 
            'tasks_number', 'completed_tasks_number'
        ]
        read_only_fields = ['id', 'created_at']

