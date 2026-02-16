import openai
import os

# ========================================================================
# CONFIGURACIÓN DE SEGURIDAD - BYTE_SHIELD
# ========================================================================

# [SUSTITUIR AQUÍ]: Introduce tu clave de API de OpenAI entre las comillas.
# Si prefieres usar una variable de entorno por seguridad, usa: os.getenv("OPENAI_API_KEY")
API_KEY_PERSONAL = "TU_API_KEY_AQUI"

# [SUSTITUIR AQUÍ]: Si usas un modelo local (como Llama a través de LM Studio o Ollama), 
# cambia esta URL por la de tu servidor local (ej. "http://localhost:1234/v1").
# Para usar OpenAI oficial, deja el valor como None.
BASE_URL_LOCAL = None 

client = openai.OpenAI(api_key=API_KEY_PERSONAL, base_url=BASE_URL_LOCAL)

def analizar_log_con_ia(linea_log):
    # [SUSTITUIR AQUÍ]: Puedes ajustar el "prompt" para que la IA sea más estricta 
    # o busque ataques específicos que menciones en el libro 'Blindaje Digital'.
    prompt = f"""
    Actúa como un experto en ciberseguridad analizando logs de servidor. 
    Detecta patrones de ataque sofisticados (SQLi, XSS, Inyección de comandos o anomalías).
    Log: {linea_log}
    Responde estrictamente en este formato: 'ESTADO: [SEGURO o AMENAZA] | MOTIVO: [breve explicación]'.
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-4", # [SUSTITUIR AQUÍ]: Usa "gpt-3.5-turbo" si quieres reducir costes de tokens.
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"ERROR: No se pudo conectar con la IA. Verifique su API Key. Detalle: {e}"

def procesar_archivo(ruta_log):
    # [SUSTITUIR AQUÍ]: Cambia "access.log" por el nombre de tu archivo de logs real (ej. "auth.log").
    if not os.path.exists(ruta_log):
        print(f"[-] Error: El archivo {ruta_log} no existe en este directorio.")
        return

    print(f"--- Iniciando Escaneo de Blindaje Digital en: {ruta_log} ---")
    
    with open(ruta_log, 'r') as archivo:
        for linea in archivo:
            if linea.strip(): # Evita procesar líneas vacías
                resultado = analizar_log_con_ia(linea.strip())
                if "AMENAZA" in resultado:
                    print(f"[!] ALERTA: {linea.strip()}")
                    print(f"    {resultado}\n")

if __name__ == "__main__":
    # [SUSTITUIR AQUÍ]: Nombre del archivo que quieres analizar.
    procesar_archivo("access.log")
