# Archivo: payments/views.py
import mercadopago
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .services import create_membership_payment_link, create_subscription_link # <-- Importa la nueva función
from courses.models import Course

class GenerateMembershipLinkView(APIView):
    # Regla estricta: Solo alumnos registrados (logueados) pueden pedir este link
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            # 1. Llamamos a nuestro "Cajero" (services.py) pasándole el usuario que está pidiendo el link
            payment_url = create_membership_payment_link(request.user)
            
            # 2. Le devolvemos la URL al frontend (React)
            return Response({"payment_url": payment_url}, status=status.HTTP_200_OK)
            
        except Exception as e:
            # Si MercadoPago se cae o hay un error, avisamos sin romper la página
            return Response({"error": f"Hubo un problema al generar el pago: {str(e)}"}, status=status.HTTP_400_BAD_REQUEST)
        

class GenerateSubscriptionLinkView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            # 1. Ahora pedimos el ID numérico del curso (Ej: 1, 2, 3...)
            course_id = request.data.get("course_id")
            
            # 2. Buscamos el objeto curso real en la base de datos usando ese ID
            course = Course.objects.get(id=course_id)
            
            # 3. Le pasamos el objeto completo a nuestro servicio
            link = create_subscription_link(request.user, course)
            
            return Response({"subscription_url": link}, status=status.HTTP_200_OK)
            
        except Course.DoesNotExist:
            return Response({"error": "El curso no existe"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class CreatePreferenceView(APIView):
    # Regla: Solo alumnos logueados
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            # 1. Conectamos con Mercado Pago
            sdk = mercadopago.SDK(settings.MERCADOPAGO_ACCESS_TOKEN)

            # 2. Recibimos los datos
            title = request.data.get("title", "Curso en Beat")
            price = float(request.data.get("price", 10000)) 

            # 3. Armamos el ticket
            preference_data = {
                "items": [
                    {
                        "title": title,
                        "quantity": 1,
                        "currency_id": "ARS",
                        "unit_price": price
                    }
                ],
                "back_urls": {
                    "success": "http://localhost:5173/dashboard",
                    "failure": "http://localhost:5173/dashboard",
                    "pending": "http://localhost:5173/dashboard"
                },
                
            }

            # 4. Creamos la preferencia
            preference_response = sdk.preference().create(preference_data)
            
            # 👇 MICRÓFONO OCULTO: Imprimimos la respuesta de Mercado Pago en la consola
            print("\n🕵️‍♂️ RESPUESTA DE MERCADO PAGO:", preference_response, "\n")
            
            preference = preference_response.get("response", {})

            # Si Mercado Pago no nos devolvió el link, frenamos y avisamos
            if "init_point" not in preference:
                return Response({"error": "Mercado Pago rechazó el ticket.", "detalle": preference}, status=400)

            # 5. Si todo salió bien, devolvemos el link a React
            return Response({
                "init_point": preference["init_point"],
                "preference_id": preference["id"]
            })

        except Exception as e:
            print("\n❌ ERROR INTERNO:", str(e), "\n")
            return Response({"error": str(e)}, status=400)