from django.contrib import admin
from django.urls import path
from analyzer.views import dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dashboard, name='dashboard'),  # Esto le dice a Django que cargue tu dashboard en la página principal
]