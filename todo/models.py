from django.db import models

# Create your models here.
class Todo(models.Model):
    todo_title = models.CharField(max_length=250)
    todo_description = models.TextField()
    created_at = models.DateTimeField("created_at", auto_now_add=True)


class Author(models.Model):
    todos = models.ForeignKey(Todo, on_delete=models.CASCADE, null=True, blank=True, default=None)
    author_name = models.CharField(max_length=100)