# todo_app/urls.py
from rest_framework.routers import DefaultRouter
from .views import TodoViewSet

router = DefaultRouter()
# Register the TodoViewSet to be available at the path 'todos'
router.register(r'todos', TodoViewSet)

urlpatterns = router.urls