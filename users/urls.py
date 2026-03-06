from django.urls import path
from .views import UserProfileView, RegisterView
from .views import ContactMessageCreateView
urlpatterns = [
    # La ventanilla para que el Navbar sepa quién está conectado
    path('me/', UserProfileView.as_view(), name='user-profile'),
    
    # La nueva ventanilla para recibir los datos de registro
    path('register/', RegisterView.as_view(), name='register'),

    path('contacto/', ContactMessageCreateView.as_view(), name='contacto'),
]