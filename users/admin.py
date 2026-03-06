# Archivo: users/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, ContactMessage

# Registramos nuestro modelo User usando la clase UserAdmin de Django
# Esto asegura que las contraseñas se vean como hashes y no texto plano
admin.site.register(User, UserAdmin)
admin.site.register(ContactMessage)