# Archivo: courses/models.py
from django.db import models
from django.conf import settings  # Importamos settings para referenciar a NUESTRO usuario
from django.db import models

class Course(models.Model):

    AGE_GROUPS = [
        ('NINOS', 'Niños'),
        ('ADOLESCENTES', 'Adolescentes'),
        ('ADULTOS', 'Adultos'),
        ('MIXTO', 'Todas las edades'),
    ]
    # Título del curso
    title = models.CharField(max_length=200)
    
    # SLUG: Es la URL amigable. 
    # En vez de "escuela.com/curso/1", será "escuela.com/curso/introduccion-al-oleo"
    # Es vital para el SEO y para que React encuentre el curso fácil.
    slug = models.SlugField(unique=True)
    
    description = models.TextField()

    audience = models.CharField(
        max_length=20, 
        choices=AGE_GROUPS, 
        default='MIXTO',
        verbose_name="Público Objetivo"
    )
    
    # PRECIO: Siempre usa DecimalField para dinero. 
    # FloatField tiene errores de redondeo (0.1 + 0.2 = 0.300000004). Decimal es exacto.
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    # IMAGEN: Requiere Pillow instalado. 'upload_to' organiza las fotos en carpetas.
    thumbnail = models.ImageField(upload_to='courses/thumbnails/', blank=True, null=True)
    
    # RELACIÓN: Un curso pertenece a un Instructor (User).
    # on_delete=models.CASCADE significa: Si borras al usuario, se borran sus cursos.
    instructor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # 👇 Agrega esto AL FINAL de tu archivo models.py 👇

class CourseSchedule(models.Model):
    # Esta es la "cuerda" que une al profesor con el curso
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='schedules')
    
    teacher = models.CharField(max_length=100, help_text="Ej: Natalia Bressan")
    day_time = models.CharField(max_length=100, help_text="Ej: Martes 18:00 a 19:30hs")
    
    class Meta:
        verbose_name = "Horario y Profesor"
        verbose_name_plural = "Horarios y Profesores"

    def __str__(self):
        return f"{self.teacher} - {self.day_time}"

class CourseMaterial(models.Model):
    # ¿A qué curso pertenece este material?
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='materials')
    
    title = models.CharField(max_length=200, help_text="Ej: Pista de audio para practicar")
    
    # Opción A: Archivo físico (Audio, PDF, Imagen). Puede quedar en blanco.
    file = models.FileField(upload_to='course_materials/', null=True, blank=True)
    
    # Opción B: Link externo (YouTube, Drive). Puede quedar en blanco.
    link = models.URLField(max_length=500, null=True, blank=True)
    
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.course.title}"
    
class GalleryImage(models.Model):
    title = models.CharField(max_length=200, verbose_name="Título de la foto")
    image = models.ImageField(upload_to='gallery/', verbose_name="Archivo de Imagen")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    

class Teacher(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nombre del Profesor")
    role = models.CharField(max_length=100, verbose_name="Disciplina (Ej: Prof. de Teatro)")
    bio = models.TextField(verbose_name="Currículum / Biografía")
    photo = models.ImageField(upload_to='staff/', verbose_name="Foto de perfil")

    def __str__(self):
        return self.name