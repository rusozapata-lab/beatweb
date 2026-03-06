# Archivo: courses/views.py
from .permissions import IsInstructorOrReadOnly
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework import generics, permissions
from .models import Course, CourseMaterial, CourseSchedule # (o lo que ya tuvieras ahí)
from .serializers import CourseSerializer, CourseMaterialSerializer
from .models import Teacher
from .serializers import TeacherSerializer
from rest_framework import viewsets
from .models import GalleryImage
from .serializers import GallerySerializer

class CourseListAPIView(generics.ListCreateAPIView):
    # Definimos qué datos vamos a mostrar (todos los cursos)
    queryset = Course.objects.all()
    # Definimos cómo convertir esos datos a JSON
    serializer_class = CourseSerializer
    
    # PERMISOS DE SEGURIDAD:
    # IsAuthenticatedOrReadOnly significa:
    # - Si vienes a ver (GET) -> Pasa, no necesitas login.
    # - Si vienes a crear (POST) -> ¡ALTO! Necesitas estar logueado.
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    # --- LA SOLUCIÓN A TU ERROR (IntegrityError) ---
    # Este método se ejecuta automáticamente cuando intentas crear un curso.
    # Le dice a Django: "Antes de guardar, rellena el campo 'instructor' con el usuario actual".
    def perform_create(self, serializer):
        serializer.save(instructor=self.request.user)

class CourseDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    # El usuario debe estar logueado para editar, y además, debe ser el dueño
    permission_classes = [IsAuthenticatedOrReadOnly, IsInstructorOrReadOnly]

class CourseMaterialListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = CourseMaterialSerializer
    permission_classes = [permissions.IsAuthenticated]

    # 1. Cuando alguien pregunta por los materiales, le damos solo los de este curso:
    def get_queryset(self):
        course_id = self.kwargs['course_id']
        return CourseMaterial.objects.filter(course_id=course_id)

    # 2. Cuando el profesor sube un material, lo enganchamos al curso automáticamente:
    def perform_create(self, serializer):
        course_id = self.kwargs['course_id']
        curso = Course.objects.get(id=course_id)
        serializer.save(course=curso)

class GalleryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = GalleryImage.objects.all().order_by('-created_at')
    serializer_class = GallerySerializer

class TeacherViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer