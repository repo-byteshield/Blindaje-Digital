import re
import openai

# ========================================================================
# MÓDULO DE DEFENSA CONTRA PHISHING - BYTE_SHIELD
# ========================================================================

# [SUSTITUIR AQUÍ]: Tu API Key de OpenAI para el análisis de NLP.
API_KEY = "TU_API_KEY_AQUI"
client = openai.OpenAI(api_key=API_KEY)

def analizar_contenido_nlp(texto):
    """Analiza la semántica del texto buscando urgencia, amenazas o suplantación."""
    prompt = f"""
    Analiza este mensaje buscando indicadores de phishing o fraude. 
    Busca: Urgencia falsa, solicitud de credenciales, tono amenazante o premios inesperados.
    Mensaje: {texto}
    Responde en este formato:
    NIVEL DE RIESGO: [Bajo/Medio/Crítico]
    VERDICTO: [Breve explicación de la intención detectada]
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error en el análisis de NLP: {e}"

def verificar_url(url):
    """Analiza la estructura de la URL en busca de técnicas de ofuscación."""
    # [SUSTITUIR AQUÍ]: Puedes añadir más patrones de dominios sospechosos.
    patrones_peligrosos = [r"login", r"verify", r"update", r"account", r"bank", r"secure"]
    puntuacion_riesgo = 0
    
    # Detectar si usa IP en lugar de nombre de dominio
    if re.search(r"(\d{1,3}\.){3}\d{1,3}", url):
        puntuacion_riesgo += 40
    
    # Detectar exceso de subdominios o palabras clave de phishing
    for palabra in patrones_peligrosos:
        if palabra in url.lower():
            puntuacion_riesgo += 15
            
    return puntuacion_riesgo

def escanear_amenaza(email_body, url=None):
    print("--- Iniciando Análisis de Blindaje Digital ---")
    
    # 1. Análisis de URL si existe
    if url:
        riesgo_url = verificar_url(url)
        print(f"[+] Riesgo técnico de URL: {riesgo_url}/100")
    
    # 2. Análisis Semántico (NLP)
    print("[+] Analizando intención del mensaje mediante NLP...")
    veredicto_ia = analizar_contenido_nlp(email_body)
    print(f"\n{veredicto_ia}")

# --- Ejemplo de uso con un caso típico de phishing ---
if __name__ == "__main__":
    cuerpo_correo = "URGENTE: Su cuenta bancaria ha sido bloqueada. Inicie sesión inmediatamente para evitar cargos adicionales."
    enlace_sospechoso = "http://192.168.10.1/verify-account-secure"
    
    escanear_amenaza(cuerpo_correo, enlace_sospechoso)
