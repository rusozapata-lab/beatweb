from django.urls import path
from .views import MyEnrollmentsListAPIView, EnrollCourseView, CourseStudentsAPIView # <-- Importa la vista nueva

urlpatterns = [
    path('me/', MyEnrollmentsListAPIView.as_view(), name='my-enrollments'),
    # 👇 Agregamos la ruta para el botón de inscripción 👇
    path('enroll/<int:course_id>/', EnrollCourseView.as_view(), name='enroll-course'),

    path('course/<int:course_id>/students/', CourseStudentsAPIView.as_view(), name='course-students'),
]
