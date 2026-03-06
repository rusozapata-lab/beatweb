# Archivo: payments/services.py
import mercadopago
from django.conf import settings

def create_membership_payment_link(user):
    sdk = mercadopago.SDK(settings.MERCADOPAGO_ACCESS_TOKEN)

    preference_data = {
        "items": [
            {
                "id": "MATRICULA",
                "title": "Matrícula Anual",
                "quantity": 1,
                "unit_price": 15000,  
                "currency_id": "ARS",   
            }
        ],

        # 👇 AGREGAMOS ESTE BLOQUE EXACTO 👇
        #"payer": {
        #    "email": "TESTUSER442584699557804617@testuser.com" 
        #},

        "external_reference": str(user.id),  # <--- ¡VITAL! Para saber quién paga
        # ------------------------------

        # 🚨 MODO BINARIO: Simplifica el proceso (SÍ o NO)
        "binary_mode": True,
        
        # 🚨 SOLUCIÓN: Usamos direcciones web reales (HTTPS) temporalmente
        "back_urls": {
            "success": "https://www.google.com",
            "failure": "https://www.google.com",
            "pending": "https://www.google.com"
        },
        "auto_return": "approved",

        # 👇 AGREGAR ESTA LÍNEA (Reemplaza con tu URL de Ngrok actual)
        "notification_url": "https://lelia-tyronic-charlene.ngrok-free.dev/api/payments/webhook/", 
    }

    preference_response = sdk.preference().create(preference_data)
    
    if preference_response.get("status") != 201:
        error_msg = preference_response.get("response", "Error desconocido")
        raise Exception(f"El banco rechazó la operación: {error_msg}")

    preference = preference_response["response"]
    link = preference.get("sandbox_init_point") or preference.get("init_point")
    
    if not link:
        raise Exception("El banco aprobó, pero no devolvió ningún link de pago.")

    return link




def create_subscription_link(user, course, price=20): # Dejamos $1 para que las pruebas sean baratas
    
    sdk = mercadopago.SDK(settings.MERCADOPAGO_ACCESS_TOKEN)

    # 👇 EL TRUCO MAGISTRAL: Unimos los dos IDs con una barra vertical (Ej: "1|2")
    ext_ref = f"{user.id}|{course.id}" 
    
    subscription_data = {
        "reason": f"Suscripción Mensual - {course.title}",
        "external_reference": ext_ref, # <-- Mandamos el código fusionado a Mercado Pago
        "payer_email": "test_user_442584699557804617@testuser.com", # Tu correo exacto de MP
        "auto_recurring": {
            "frequency": 1,
            "frequency_type": "months",
            "transaction_amount": price,
            "currency_id": "ARS"
        },
        "back_url": "https://www.google.com",
        "status": "pending"
    }

    # Nota: Aquí usamos .preapproval() en lugar de .preference()
    subscription_response = sdk.preapproval().create(subscription_data)
    
    # RAYOS X (Para ver si falla)
    if subscription_response.get("status") != 201:
        print("🚨 ERROR SUSCRIPCIÓN:", subscription_response)
        raise Exception("Error al crear la suscripción")

    # En suscripciones, el link se llama 'init_point' directo
    return subscription_response["response"]["init_point"]