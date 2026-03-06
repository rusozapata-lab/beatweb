from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics
from rest_framework.permissions import AllowAny
from django.contrib.auth import get_user_model
from .serializers import RegisterSerializer
from .models import ContactMessage
from .serializers import ContactMessageSerializer

User = get_user_model()

class UserProfileView(APIView):
    # ¡El Patovica de Django! Solo responde si traen la pulsera (Token)
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        return Response({
            "id": user.id,
            "username": user.username,
            # Si el alumno no configuró su nombre real, mostramos su username
            "first_name": user.first_name if user.first_name else user.username, 
            "email": user.email
        })
    
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    # AllowAny permite que gente SIN iniciar sesión pueda usar esta ruta
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer

class ContactMessageCreateView(generics.CreateAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [AllowAny]