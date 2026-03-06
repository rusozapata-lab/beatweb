from django.urls import path
from .views import CreatePreferenceView

urlpatterns = [
    # Esta es la puerta exacta que React está buscando
    path('create_preference/', CreatePreferenceView.as_view(), name='create-preference'),
]