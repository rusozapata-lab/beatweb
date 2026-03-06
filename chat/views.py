# Archivo: chat/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny # Por ahora, cualquiera puede chatear
from .services import get_ai_response # Importamos nuestro servicio inteligente

class ChatAPIView(APIView):
    # Permitimos que cualquier visitante hable con la IA
    permission_classes = [AllowAny]

    def post(self, request):
        # 1. Extraemos el mensaje que envía React
        user_message = request.data.get('message')

        # 2. Validación: ¿Qué pasa si mandan un mensaje vacío?
        if not user_message:
            return Response(
                {"error": "Debes enviar un mensaje."}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        # 3. Le pasamos el mensaje a nuestro "Cerebro" (services.py)
        ai_reply = get_ai_response(user_message)

        # 4. Devolvemos la respuesta empaquetada en JSON para React
        return Response({"response": ai_reply}, status=status.HTTP_200_OK)
