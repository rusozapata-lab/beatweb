# Archivo: courses/urls.py
from django.urls import path
from .views import CourseListAPIView, CourseDetailAPIView
from .views import CourseMaterialListCreateAPIView, GalleryViewSet
from .views import TeacherViewSet

urlpatterns = [
    # Ruta para ver TODOS los cursos (Ej: /api/courses/)
    path('', CourseListAPIView.as_view(), name='course-list'),
    
    # Ruta para ver UN SOLO curso por su ID (Ej: /api/courses/1/)
    path('<int:pk>/', CourseDetailAPIView.as_view(), name='course-detail'),

    path('<int:course_id>/materials/', CourseMaterialListCreateAPIView.as_view(), name='course-materials'),

    path('gallery/', GalleryViewSet.as_view({'get': 'list'}), name='gallery-list'),

    path('staff/', TeacherViewSet.as_view({'get': 'list'}), name='staff-list'),

    path('staff/<int:pk>/', TeacherViewSet.as_view({'get': 'retrieve'}), name='staff-detail'),
]