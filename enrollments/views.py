from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models import Enrollment
from .serializers import EnrollmentSerializer
# 👇 Importamos el modelo de Curso para poder buscarlo 👇
from courses.models import Course 

# --------------------------------------------------------
# VENTANILLA 1: La que ya tenías (Para el Dashboard)
# --------------------------------------------------------
class MyEnrollmentsListAPIView(generics.ListAPIView):
    serializer_class = EnrollmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Enrollment.objects.filter(student=self.request.user)

# --------------------------------------------------------
# VENTANILLA 2: LA NUEVA (Para el botón de Inscripción)
# --------------------------------------------------------
class EnrollCourseView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, course_id):
        try:
            # Buscamos el curso que el alumno quiere
            course = Course.objects.get(id=course_id)
        except Course.DoesNotExist:
            return Response({"error": "Curso no encontrado"}, status=status.HTTP_404_NOT_FOUND)

        # Magia pura: get_or_create busca si ya está inscrito. Si no, lo inscribe.
        enrollment, created = Enrollment.objects.get_or_create(
            student=request.user,
            course=course,
            defaults={'is_paid': False} # Entra como pendiente de pago
        )

        if not created:
            # Si 'created' es Falso, significa que ya estaba en la base de datos
            return Response({"message": "Ya estás inscrito en este curso."}, status=status.HTTP_400_BAD_REQUEST)

        return Response({"message": "¡Inscripción exitosa!"}, status=status.HTTP_201_CREATED)

class CourseStudentsAPIView(APIView):
    # Solo profesores logueados pueden entrar
    permission_classes = [IsAuthenticated]

    def get(self, request, course_id):
        try:
            curso = Course.objects.get(id=course_id)
            
            # 🛑 SEGURIDAD: ¿Este profesor es el dueño del curso?
            if curso.instructor != request.user:
                return Response({"error": "No tienes permiso para ver este curso."}, status=403)

            # Buscamos todas las inscripciones de este curso
            inscripciones = Enrollment.objects.filter(course=curso)
            
            # Armamos una lista limpia para React
            data = []
            for ins in inscripciones:
                data.append({
                    "id": ins.id,
                    "student_username": ins.student.username,
                    "student_email": ins.student.email,
                    "is_paid": ins.is_paid,
                    "enrolled_at": ins.enrolled_at.strftime("%d/%m/%Y")
                })
            
            return Response(data, status=200)

        except Course.DoesNotExist:
            return Response({"error": "Curso no encontrado."}, status=404)