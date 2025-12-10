# todo_app/views.py
from rest_framework import viewsets
from .models import Todo
from .serializers import TodoSerializer

class TodoViewSet(viewsets.ModelViewSet):
    # Retrieve all Todo objects from the database
    queryset = Todo.objects.all()
    # Use the serializer we defined to handle data
    serializer_class = TodoSerializer