# Archivo: chat/urls.py
from django.urls import path
from .views import ChatAPIView

urlpatterns = [
    # La ruta final será: /api/chat/ask/
    path('ask/', ChatAPIView.as_view(), name='chat-ask'),
]