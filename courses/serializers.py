from rest_framework import serializers
from .models import Course, CourseSchedule, CourseMaterial
from .models import GalleryImage
from .models import Teacher

# 1. Empaquetador pequeño (Para el horario)
class CourseScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseSchedule
        fields = ['id', 'teacher', 'day_time']

class CourseMaterialSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseMaterial
        fields = ['id', 'title', 'file', 'link', 'uploaded_at']
        
# 2. Empaquetador principal (El que ya tenías)
class CourseSerializer(serializers.ModelSerializer):
    # 👇 "Magia Senior": Metemos la lista de horarios adentro del curso
    schedules = CourseScheduleSerializer(many=True, read_only=True)

    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'price', 'thumbnail', 'created_at', 'instructor', 'schedules']
        # (Asegúrate de haber borrado 'teacher' y 'schedule' de esta lista)

class GallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = GalleryImage
        fields = ['id', 'title', 'image', 'created_at']

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__' # Esto envía id, name, role, bio y photo

