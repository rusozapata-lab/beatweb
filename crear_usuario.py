# Archivo: crear_usuario.py
import requests
import json

# TU TOKEN DE VENDEDOR (El que empieza con APP_USR)
ACCESS_TOKEN = "APP_USR-6304858154714215-021311-1bd09d93d77759279d8d255f39024e7b-3202479346"

def crear_usuario_fuerza_bruta():
    print("⏳ Conectando directamente a la API de MercadoPago...")

    url = "https://api.mercadopago.com/users/test_user"
    
    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }
    
    data = {
        "site_id": "MLA", # Argentina
        "description": "Alumno Prueba Script"
    }

    try:
        # Petición directa al servidor
        response = requests.post(url, headers=headers, json=data)
        
        if response.status_code == 201:
            usuario = response.json()
            print("\n" + "✅" * 20)
            print(" ¡VICTORIA! USUARIO CREADO ")
            print("✅" * 20)
            print(f"📧 EMAIL REAL:    {usuario['email']}") 
            print("-" * 40)
            print("👉 COPIA ESTE EMAIL Y PÉGALO EN services.py")
        else:
            print("❌ Error:", response.text)

    except Exception as e:
        print("❌ Error de conexión:", e)

if __name__ == "__main__":
    crear_usuario_fuerza_bruta()