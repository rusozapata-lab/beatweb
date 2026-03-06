from django.contrib import admin
from .models import Course, CourseSchedule
from .models import GalleryImage
from .models import Teacher

# 1. Creamos la "Tabla incrustada"
class CourseScheduleInline(admin.TabularInline):
    model = CourseSchedule
    extra = 1 # Te mostrará 1 fila vacía por defecto para agregar

# 2. Modificamos el administrador del Curso para que la incluya
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'created_at')
    search_fields = ('title',)
    # 👇 ¡Aquí metemos la tabla! 👇
    inlines = [CourseScheduleInline]

# 3. Registramos todo
admin.site.register(Course, CourseAdmin)

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at') # Para que se vea lindo en la lista

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'role') # Para que la lista se vea ordenada
    search_fields = ('name', 'role')