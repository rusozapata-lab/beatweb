from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import User, ContactMessage

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    # Específicamos que la contraseña es "Solo para escribir" (no se devuelve por seguridad)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password', 'email', 'first_name', 'last_name']

    def create(self, validated_data):
        # Usamos create_user (y no create normal) para que la contraseña se encripte 🔒
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', '')
        )
        return user
    
class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = '__all__'