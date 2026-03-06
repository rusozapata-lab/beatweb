# Archivo: chat/services.py
from groq import Groq
from django.conf import settings
from courses.models import Course  # <-- IMPORTANTE: Traemos el modelo de cursos

client = Groq(api_key=settings.GROQ_API_KEY)

def get_ai_response(user_message):
    try:
        # 1. LEEMOS LA BASE DE DATOS
        # Obtenemos todos los cursos que has creado en el admin
        courses = Course.objects.all()
        
        # 2. ARMAMOS EL CATÁLOGO EN TEXTO PARA LA IA
        course_list_text = ""
        for course in courses:
            # Formateamos cada curso en una línea (Ej: "- Curso de Acuarela ($50.00)")
            course_list_text += f"- {course.title} (Precio: ${course.price}): {course.description}\n"
            
        # Por si no has creado ningún curso todavía
        if not course_list_text:
            course_list_text = "Actualmente no tenemos cursos disponibles."

        # 3. EL NUEVO "PROMPT" DEL SISTEMA (Las reglas del juego)
        system_prompt = f"""
        Eres el asistente virtual amable de una Escuela de Artes. 
        Ayudas a los alumnos a elegir cursos y resuelves dudas. 
        Responde de forma clara, breve y entusiasta. Tu idioma principal es el español.
        
        REGLA DE ORO: Solo debes recomendar los cursos que están en nuestra base de datos. 
        No inventes cursos. Si preguntan por algo que no enseñamos, diles amablemente que no lo tenemos y sugiere uno de la lista.
        
        Aquí está el catálogo actualizado de nuestros cursos reales:
        {course_list_text}
        """

        # 4. ENVIAMOS TODO A GROQ
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            model="llama-3.1-8b-instant", 
        )
        
        return chat_completion.choices[0].message.content
        
    except Exception as e:
        print(f"Error con IA: {e}")
        return "Lo siento, mi cerebro artificial está tomando un descanso. ¿Puedes intentar en unos minutos?"