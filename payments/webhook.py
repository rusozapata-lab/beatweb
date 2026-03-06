# Archivo: payments/webhook.py
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from django.contrib.auth import get_user_model
from django.conf import settings
from enrollments.models import AnnualMembership, Enrollment
from courses.models import Course
import mercadopago
import json

User = get_user_model()

@csrf_exempt
def mercadopago_webhook(request):
    if request.method == 'POST':
        try:
            # 1. Obtenemos los datos que nos manda MP
            # A veces vienen en el body (JSON) y a veces como parámetros GET (según la versión)
            topic = request.GET.get('topic') or request.GET.get('type')
            resource_id = request.GET.get('id') or request.GET.get('data.id')

            # Si viene por JSON (lo más común ahora)
            if not topic or not resource_id:
                data = json.loads(request.body)
                topic = data.get('type')
                resource_id = data.get('data', {}).get('id')

            print(f"🔔 WEBHOOK RECIBIDO: {topic} - ID: {resource_id}")

            # 2. Conectamos con MP para preguntar los detalles
            sdk = mercadopago.SDK(settings.MERCADOPAGO_ACCESS_TOKEN)

            # --- CASO A: PAGO ÚNICO (MATRÍCULA) ---
            if topic == 'payment':
                payment_info = sdk.payment().get(resource_id)
                payment = payment_info.get("response", {})
                status = payment.get("status")
                external_ref = payment.get("external_reference") # Aquí viene el ID del alumno

                if status == 'approved':
                    # 👇 AGREGAMOS ESTA VERIFICACIÓN 👇
                    if '|' in str(external_ref):
                        print("🔹 Pago de suscripción detectado. Lo manejará el evento 'preapproval'.")
                    else:
                        # Si NO tiene barra, es una Matrícula Anual normal
                        print(f"✅ PAGO APROBADO del usuario ID: {external_ref}")
                        try:
                            # Buscamos al alumno y activamos la matrícula
                            user = User.objects.get(id=int(external_ref))
                    
                            # Usamos get_or_create por si no tenía la ficha creada aún
                            membership, created = AnnualMembership.objects.get_or_create(student=user)
                            membership.is_paid = True
                            membership.save()
                            print("🎉 ¡Matrícula activada en Base de Datos!")
                        except User.DoesNotExist:
                            print(f"🚨 Error: El usuario con ID {external_ref} no existe.")

            # --- CASO B: SUSCRIPCIÓN (DISCIPLINA) ---
            elif topic in ['subscription_preapproval', 'subscription_authorized_payment']:
                # Preguntamos por el estado de la suscripción
                sub_info = sdk.preapproval().get(resource_id)
                sub = sub_info.get("response", {})
                status = sub.get("status")
                external_ref = sub.get("external_reference")

                reason = sub.get("reason", "")

                if status == 'authorized': # 'authorized' significa que está activa
                    print(f"✅ SUSCRIPCIÓN ACTIVA del usuario ID: {external_ref}")
                    try:
                        # 1. CORTAMOS EL TEXTO: "1|2" se convierte en user_id_str=1, course_id_str=2
                        user_id_str, course_id_str = external_ref.split('|')
                       
                        # 2. Buscamos usando los IDs matemáticamente exactos
                        user = User.objects.get(id=int(user_id_str))
                        course = Course.objects.get(id=int(course_id_str))
                        
                        # 3. Anotamos al alumno (o lo buscamos si ya estaba)
                        enrollment, created = Enrollment.objects.get_or_create(
                        student=user,
                        course=course
                        )
                        
                        # 4. ¡Le damos acceso! (Cambiamos is_paid a True)
                        enrollment.is_paid = True 
                        enrollment.save()
                        
                        print(f"🎉 ¡Inscripción a '{course.title}' activada en BD para el alumno {user.username}!")
                        
                    except ValueError:
                        print(f"🚨 Error: El external_reference '{external_ref}' no tiene formato ID|ID.")
                    except Course.DoesNotExist:
                        print(f"🚨 Error: No existe un curso con ID {course_id_str}.")
                    except User.DoesNotExist:
                        print(f"🚨 Error: El usuario con ID {user_id_str} no existe.")
            
            return HttpResponse(status=200)

        except Exception as e:
            print("❌ Error en webhook:", e)
            return HttpResponse(status=400)
    
    return HttpResponse(status=200)