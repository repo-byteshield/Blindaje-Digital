import openai
import os

# Configuración de Byte_Shield
client = openai.OpenAI(api_key="TU_API_KEY_AQUI")

def analizar_log_con_ia(linea_log):
    prompt = f"""
    Actúa como un experto en ciberseguridad analizando logs de servidor. 
    Detecta patrones de ataque sofisticados (SQLi, XSS, Inyección de comandos o anomalías de IA).
    Log: {linea_log}
    Responde solo: 'SEGURO' o 'AMENAZA: [razón breve]'.
    """
    
    response = client.chat.completions.create(
        model="gpt-4", # O gpt-3.5-turbo para ahorrar costes
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

def procesar_archivo(ruta):
    print(f"--- Iniciando Escaneo de Blindaje Digital en: {ruta} ---")
    with open(ruta, 'r') as archivo:
        for linea in archivo:
            resultado = analizar_log_con_ia(linea.strip())
            if "AMENAZA" in resultado:
                print(f"[!] ALERTA DETECTADA: {linea.strip()} -> {resultado}")

# Ejemplo de uso
if __name__ == "__main__":
    procesar_archivo("access.log")
