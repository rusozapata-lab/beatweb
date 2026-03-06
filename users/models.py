# Archivo: users/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    # Definimos los roles posibles usando TextChoices (Mejor práctica que usar strings sueltos)
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Administrador"
        STUDENT = "STUDENT", "Estudiante"
        TEACHER = "TEACHER", "Profesor"

    role = models.CharField(
        max_length=50, 
        choices=Role.choices, 
        default=Role.STUDENT
    )
    
    # Campos opcionales pero útiles para una escuela
    bio = models.TextField(blank=True, null=True)  # Biografía
    
    # EMAIL como identificador principal (Opcional, pero recomendado en 2024)
    # Por defecto Django usa 'username'. Si quieres login con email, avísame después.
    # Por ahora dejaremos el estándar.

    def save(self, *args, **kwargs):
        # Si es superusuario (creado por consola), forzamos el rol ADMIN
        if self.is_superuser:
            self.role = self.Role.ADMIN
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.username} ({self.role})"
    
class ContactMessage(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField()
    mensaje = models.TextField()
    fecha_envio = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Mensaje de {self.nombre} {self.apellido} - {self.email}"