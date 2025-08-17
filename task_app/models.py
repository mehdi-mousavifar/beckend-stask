from django.db import models
# Create your models here.

class Task(models.Model):
    status_choices = (
    ('pending', 'Pending'),
    ('in_progress', 'In Progress'),
    ('completed', 'Completed'),
    )
    priority_choices = (
    ('high', 'High'),
    ('medium', 'Medium'),
    ('low', 'Low'),
    )
    title = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)    
    priority = models.CharField(choices=priority_choices)
    completed = models.BooleanField(default=False)
    due_date = models.DateField(null=True, blank=True)
    status = models.CharField(choices=status_choices)
    created_at = models.DateTimeField(auto_now_add=True)
    project = models.ForeignKey('Project', on_delete=models.CASCADE, null=True, blank=True, related_name='tasks')
    
    def __str__(self):
        return self.title



class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    # Get projects with dynamic counts
    
    