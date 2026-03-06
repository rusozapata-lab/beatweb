# Archivo: enrollments/admin.py
from django.contrib import admin
from .models import Enrollment, AnnualMembership

# --- 1. PANEL DE INSCRIPCIONES A CURSOS (El que ya teníamos) ---
@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'is_paid', 'enrolled_at')
    list_filter = ('is_paid', 'course')
    search_fields = ('student__username', 'student__email', 'course__title')
    list_editable = ('is_paid',)

# --- 2. PANEL DE LA MATRÍCULA ANUAL (El nuevo que acabamos de crear) ---
@admin.register(AnnualMembership)
class AnnualMembershipAdmin(admin.ModelAdmin):
    list_display = ('student', 'is_paid', 'valid_until')
    list_editable = ('is_paid',) 
    search_fields = ('student__username', 'student__email')