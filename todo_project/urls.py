# todo_project/urls.py
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView # Import RedirectView

urlpatterns = [
    # Add a redirect from the empty path to the desired API path
    path('', RedirectView.as_view(url='api/', permanent=True)), # NEW LINE
    path('admin/', admin.site.urls),
    path('api/', include('todo_app.urls')),
]