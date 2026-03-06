# Archivo: enrollments/models.py

from rest_framework.permissions import IsAuthenticated
from django.db import models
from django.conf import settings
from courses.models import Course

class Enrollment(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    
    enrolled_at = models.DateTimeField(auto_now_add=True)
    
    # ESTE ES EL CAMPO CLAVE
    # Si pagan por Stripe, el sistema lo pone en True solo.
    # Si pagan en efectivo, tú entras al admin y le pones el check ✅.
    is_paid = models.BooleanField(default=False)

    class Meta:
        unique_together = ('student', 'course') # Un alumno no se inscribe doble

    def __str__(self):
        return f"{self.student} - {self.course}"
    
    # Archivo: enrollments/models.py
# ... (deja el código de Enrollment que ya tenías arriba) ...

class AnnualMembership(models.Model):
    """
    Controla si el alumno pagó la inscripción anual de $15.000
    """
    # OneToOneField significa: Un alumno solo puede tener UNA matrícula anual activa.
    student = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='annual_membership')
    
    # ¿Ya pagó los $15.000?
    is_paid = models.BooleanField(default=False)
    
    # ¿Hasta cuándo le dura esta inscripción? (Ej: 1 año desde que pagó)
    valid_until = models.DateField(null=True, blank=True, help_text="Fecha de vencimiento de la matrícula")

    def __str__(self):
        estado = "PAGADO" if self.is_paid else "DEUDA"
        return f"Matrícula de {self.student.username} - {estado}"
    
