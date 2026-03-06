from rest_framework import serializers
from .models import Enrollment

class EnrollmentSerializer(serializers.ModelSerializer):
    course_title = serializers.CharField(source='course.title', read_only=True)
    course_image = serializers.ImageField(source='course.thumbnail', read_only=True)
    
    # 👇 1. Creamos un campo nuevo para extraer los horarios del curso
    schedules = serializers.SerializerMethodField()

    class Meta:
        model = Enrollment
        # 👇 2. Agregamos 'schedules' a la lista
        fields = ['id', 'course', 'course_title', 'course_image', 'is_paid', 'enrolled_at', 'schedules']

    # 👇 3. Esta función busca todos los profesores y horarios de ese curso y los arma en una lista
    def get_schedules(self, obj):
        return [
            {"teacher": s.teacher, "day_time": s.day_time} 
            for s in obj.course.schedules.all()
        ]