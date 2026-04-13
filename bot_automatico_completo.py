import os
import json
import re
import time
import requests
from collections import Counter
from datetime import datetime
from gtts import gTTS
from moviepy.editor import *

# ============================================================
# 1. CONFIGURACIÓN
# ============================================================

# Cargar configuración existente
with open('config.json', 'r') as f:
    config = json.load(f)

# Crear carpetas necesarias
os.makedirs(config['output_folder'], exist_ok=True)
os.makedirs(config['temp_folder'], exist_ok=True)

# ============================================================
# 2. GENERAR GUION (VERSIÓN EXTENDIDA)
# ============================================================

def generar_guion_estructurado(tema, duracion_minutos=2, tipo_formato="normal"):
    """Genera un guion estructurado para el video con duración personalizada"""
    
    # Calcular palabras según duración (120-150 palabras por minuto)
    palabras_por_minuto = 135
    total_palabras = duracion_minutos * palabras_por_minuto
    
    # Ajustar según el formato
    if tipo_formato == "shorts":
        # Shorts necesita más impacto y menos pausas
        palabras_por_minuto = 150
        total_palabras = duracion_minutos * palabras_por_minuto
    
    tema_lower = tema.lower()
    
    # Detectar tipo de tema
    if any(palabra in tema_lower for palabra in ['crimen', 'asesinato', 'misterio', 'turbio', 'caso', 'desaparecido', 'muerte']):
        guion = generar_guion_misterio(tema, duracion_minutos, tipo_formato)
    elif any(palabra in tema_lower for palabra in ['python', 'programacion', 'codigo', 'ia', 'inteligencia artificial', 'tecnologia']):
        guion = generar_guion_tecnologia(tema, duracion_minutos, tipo_formato)
    else:
        guion = generar_guion_general(tema, duracion_minutos, tipo_formato)
    
    print(f"✅ Guion generado ({len(guion)} caracteres, ~{len(guion.split())} palabras)")
    return guion.strip()

def generar_guion_misterio(tema, duracion_minutos, tipo_formato):
    """Guion para temas de misterio/crimen"""
    
    if tipo_formato == "shorts":
        # Versión corta y dinámica para Shorts
        return f"""
¡Impactante! {tema} es uno de los casos más turbios de México.

¿Qué pasó realmente? Los detalles son escalofriantes.

Las investigaciones revelaron pruebas impactantes.
Testigos clave dieron testimonios escalofriantes.

Hoy, años después, el caso sigue sin resolverse completamente.

¿Tú qué opinas? Déjamelo en los comentarios.

¡Suscríbete para más casos misteriosos!
"""
    else:
        # Versión extendida para video normal
        return f"""
¡Hola a todos! Hoy vamos a hablar sobre uno de los casos más impactantes: {tema}.

[INTRODUCCIÓN]
¿Alguna vez has escuchado hablar de {tema}?
Es un caso que ha conmocionado a México y que aún hoy genera preguntas sin respuesta.
Lo que hace tan particular este suceso es la combinación de factores únicos.

[CONTEXTO]
Para entender {tema}, primero debemos conocer el contexto en el que ocurrió.
La época, el lugar y las circunstancias juegan un papel fundamental.
Las autoridades realizaron investigaciones que duraron meses.

[DESARROLLO]
Los hechos ocurrieron de manera inesperada. Nadie podía imaginar lo que sucedería.
Las primeras investigaciones apuntaban a múltiples direcciones.
Testigos presenciales dieron versiones contradictorias de los eventos.

Con el paso del tiempo, nuevos detalles fueron saliendo a la luz.
Documentos filtrados, declaraciones sorprendentes y evidencias clave.
Cada nuevo elemento añadía más capas de misterio al caso.

[ANÁLISIS PROFUNDO]
Expertos en la materia han estudiado este caso durante años.
Criminólogos, periodistas e investigadores independientes.
Las teorías van desde lo más simple hasta lo más elaborado.

Algunos apuntan a explicaciones convencionales.
Otros creen que hay elementos que desafían la lógica.
Lo cierto es que {tema} sigue siendo un tema de conversación vigente.

[CONCLUSIÓN]
En resumen, {tema} es un recordatorio de que la realidad supera a la ficción.
Si quieres conocer más detalles, te invito a investigar por tu cuenta.
Déjame en los comentarios qué opinas sobre este caso.

Si este video te ha parecido interesante, dale like y suscríbete.
¡Gracias por ver y nos vemos en el próximo video!
"""

def generar_guion_tecnologia(tema, duracion_minutos, tipo_formato):
    """Guion para temas de tecnología"""
    
    if tipo_formato == "shorts":
        return f"""
¿Sabes qué es {tema}? Te lo explico en 60 segundos.

Es la tecnología que está revolucionando el mundo.
Automatiza tareas, analiza datos y crea contenido.

Las empresas más grandes del mundo ya lo usan.
Y lo mejor: ¡tú también puedes aprenderlo!

Sígueme para más tips de tecnología.
"""
    else:
        return f"""
¡Hola a todos! Hoy vamos a hablar sobre {tema}.

[INTRODUCCIÓN]
¿Alguna vez te has preguntado qué es exactamente {tema}?
Pues en este video te lo explico de forma completa y detallada.

[¿QUÉ ES?]
{tema} es una tecnología/herramienta que está revolucionando la industria.
Nos permite automatizar tareas, analizar grandes volúmenes de datos,
y crear contenido de manera más eficiente que nunca.

[¿CÓMO FUNCIONA?]
El funcionamiento básico es más sencillo de lo que parece.
Primero, se recopila la información necesaria.
Luego, se procesa utilizando algoritmos especializados.
Finalmente, se obtienen resultados que antes tomaban horas.

[APLICACIONES PRÁCTICAS]
Las aplicaciones son prácticamente infinitas:
- Análisis de datos empresariales
- Automatización de tareas repetitivas
- Creación de contenido personalizado
- Optimización de procesos industriales

[¿CÓMO EMPEZAR?]
Para comenzar con {tema}, solo necesitas:
1. Ganas de aprender
2. Acceso a recursos gratuitos online
3. Práctica constante
4. Comunidad que te apoye

[CONCLUSIÓN]
En resumen, {tema} es una herramienta poderosa al alcance de todos.
Si quieres profundizar, te recomiendo investigar más por tu cuenta.

Dale like y suscríbete para más contenido tecnológico.
¡Gracias por ver!
"""

def generar_guion_general(tema, duracion_minutos, tipo_formato):
    """Guion general para cualquier tema"""
    
    if tipo_formato == "shorts":
        return f"""
{tema}. ¿Has escuchado sobre esto?

En solo segundos te explico por qué es importante.
Todos hablan de ello y por una buena razón.

Aprender sobre {tema} puede cambiar tu perspectiva.
¿Listo para saber más?

Sígueme para más contenido como este.
"""
    else:
        # Para video normal, generar guion más extenso basado en la duración
        num_secciones = max(3, min(duracion_minutos, 8))
        
        guion = f"""
¡Hola a todos! Hoy vamos a hablar sobre {tema}.

[INTRODUCCIÓN]
¿Alguna vez te has preguntado qué es exactamente {tema}?
En este video, te explicaré todo lo que necesitas saber de forma clara.

"""
        
        # Añadir secciones según la duración
        for i in range(1, num_secciones + 1):
            guion += f"""
[SECCIÓN {i}]
Uno de los aspectos más importantes de {tema} es...
La información disponible nos muestra que estamos ante algo relevante.
Los expertos coinciden en que esto seguirá evolucionando.

"""
        
        guion += f"""
[CONCLUSIÓN]
En resumen, {tema} es un tema fascinante que todos deberíamos conocer.
Si este video te ha parecido útil, dale like y suscríbete.

¡Gracias por ver y hasta la próxima!
"""
        return guion

def guardar_guion(guion, nombre_archivo=None):
    """Guarda el guion en un archivo"""
    if nombre_archivo is None:
        nombre_archivo = f"guion_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    ruta = os.path.join(config['temp_folder'], nombre_archivo)
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(guion)
    print(f"💾 Guion guardado en: {ruta}")
    return ruta

# ============================================================
# 3. GENERAR AUDIO CON GTTS
# ============================================================

def dividir_guion(guion, max_caracteres=4500):
    """Divide un guion largo en partes para evitar límites de gTTS"""
    if len(guion) <= max_caracteres:
        return [guion]
    
    oraciones = re.split(r'(?<=[.!?])\s+', guion)
    partes = []
    parte_actual = ""
    
    for oracion in oraciones:
        if len(parte_actual) + len(oracion) + 1 <= max_caracteres:
            parte_actual += oracion + " "
        else:
            if parte_actual:
                partes.append(parte_actual.strip())
            parte_actual = oracion + " "
    
    if parte_actual:
        partes.append(parte_actual.strip())
    
    return partes

def unir_audios(audios, salida):
    """Une múltiples archivos de audio en uno solo"""
    try:
        from pydub import AudioSegment
        
        combinado = AudioSegment.empty()
        for audio in audios:
            segmento = AudioSegment.from_mp3(audio)
            combinado += segmento
        
        combinado.export(salida, format="mp3")
        
        for audio in audios:
            if os.path.exists(audio):
                os.remove(audio)
        
        return True
    except ImportError:
        import shutil
        if len(audios) > 0:
            shutil.copy(audios[0], salida)
        return False

def generar_audio(guion, idioma='es'):
    """Genera audio a partir del guion usando gTTS"""
    print("🎤 Generando audio narrado...")
    
    try:
        partes = dividir_guion(guion)
        
        if len(partes) == 1:
            audio_path = os.path.join(config['temp_folder'], 'narracion.mp3')
            tts = gTTS(text=guion, lang=idioma, slow=False)
            tts.save(audio_path)
            print(f"  ✅ Audio generado correctamente")
            return audio_path
        else:
            print(f"  📝 Guion largo ({len(partes)} partes)")
            audio_paths = []
            
            for i, parte in enumerate(partes):
                print(f"  Procesando parte {i+1}/{len(partes)}...")
                temp_path = os.path.join(config['temp_folder'], f'narracion_parte_{i}.mp3')
                tts = gTTS(text=parte, lang=idioma, slow=False)
                tts.save(temp_path)
                audio_paths.append(temp_path)
            
            audio_final = os.path.join(config['temp_folder'], 'narracion.mp3')
            unir_audios(audio_paths, audio_final)
            print(f"  ✅ Audio generado correctamente ({len(partes)} partes unidas)")
            return audio_final
        
    except Exception as e:
        print(f"  ❌ Error generando audio: {e}")
        return None

# ============================================================
# 4. CREAR VIDEO (CON FORMATO PERSONALIZABLE)
# ============================================================

def extraer_keywords(texto):
    """Extrae palabras clave del texto"""
    texto_limpio = re.sub(r'[^\w\s]', '', texto.lower())
    palabras = texto_limpio.split()
    
    stop_words = {'el', 'la', 'los', 'las', 'un', 'una', 'de', 'y', 'o', 'pero', 
                  'es', 'son', 'fue', 'para', 'por', 'con', 'sin', 'sobre', 'del',
                  'que', 'los', 'las', 'muy', 'más', 'menos', 'si', 'no', 'ya',
                  'todo', 'esta', 'este', 'esta', 'como', 'qué', 'por', 'qué',
                  'años', 'puede', 'tiene', 'hace', 'sido', 'vamos', 'hablar'}
    
    keywords = [p for p in palabras if len(p) > 3 and p not in stop_words]
    keyword_counts = Counter(keywords)
    
    resultado = [kw for kw, _ in keyword_counts.most_common(8)]
    if not resultado:
        resultado = palabras[:8]
    
    return resultado

def buscar_imagenes_unsplash(keyword):
    """Busca imágenes en Unsplash"""
    url = "https://api.unsplash.com/search/photos"
    headers = {"Authorization": f"Client-ID {config['unsplash_api_key']}"}
    params = {
        "query": keyword,
        "per_page": 1,
        "orientation": "portrait"
    }
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data['results']:
            return data['results'][0]['urls']['regular']
        return None
    except Exception as e:
        print(f"  Error: {e}")
        return None

def crear_video(guion, nombre_salida="video_profesional.mp4", tipo_formato="normal"):
    """Crea el video profesional completo con formato personalizado"""
    
    print("\n" + "="*60)
    print(f"🎬 CREANDO VIDEO - Formato: {tipo_formato.upper()}")
    print("="*60)
    
    # Configurar resolución según formato
    if tipo_formato == "shorts":
        # Formato vertical para YouTube Shorts (9:16)
        resolucion = (1080, 1920)
        fps = 30
        duracion_maxima = 60  # Shorts máximo 60 segundos
    else:
        # Formato horizontal para video normal (16:9)
        resolucion = (1920, 1080)
        fps = 24
        duracion_maxima = None
    
    print(f"📐 Resolución: {resolucion[0]}x{resolucion[1]}")
    
    # 1. Generar audio
    audio_path = generar_audio(guion)
    if not audio_path:
        print("❌ No se pudo generar el audio")
        return None
    
    audio_clip = AudioFileClip(audio_path)
    duracion_total = audio_clip.duration
    print(f"📊 Duración del audio: {duracion_total:.1f} segundos")
    
    # Verificar duración máxima para Shorts
    if tipo_formato == "shorts" and duracion_total > duracion_maxima:
        print(f"⚠️ El audio dura {duracion_total:.1f} segundos, excede el límite de Shorts (60s)")
        respuesta = input("¿Deseas recortar el audio o cambiar a formato normal? (r/c): ")
        if respuesta.lower() == 'r':
            # Recortar audio a 60 segundos
            audio_clip = audio_clip.subclip(0, 60)
            duracion_total = 60
            print(f"✅ Audio recortado a {duracion_total} segundos")
        else:
            tipo_formato = "normal"
            resolucion = (1920, 1080)
            print("📐 Cambiando a formato normal")
    
    # 2. Extraer palabras clave
    print("\n📝 Extrayendo palabras clave del guion...")
    keywords = extraer_keywords(guion)
    print(f"🔑 Palabras clave: {', '.join(keywords)}")
    
    # 3. Calcular número de imágenes
    if tipo_formato == "shorts":
        num_imagenes = min(len(keywords), 5)
    else:
        num_imagenes = min(len(keywords), 10)
    
    duracion_por_imagen = duracion_total / num_imagenes
    print(f"🖼️ Usando {num_imagenes} imágenes")
    print(f"⏱️ {duracion_por_imagen:.1f} segundos por imagen")
    
    # 4. Descargar y crear clips
    print("\n📸 Buscando imágenes en Unsplash...")
    clips = []
    
    for i in range(num_imagenes):
        kw = keywords[i % len(keywords)]
        print(f"\n  [{i+1}/{num_imagenes}] '{kw}'")
        
        img_url = buscar_imagenes_unsplash(kw)
        if img_url:
            ruta_img = os.path.join(config['temp_folder'], f"img_{i}.jpg")
            
            try:
                response = requests.get(img_url, timeout=15)
                with open(ruta_img, 'wb') as f:
                    f.write(response.content)
                print(f"    ✅ Imagen descargada")
                
                # Crear clip
                clip = ImageClip(ruta_img, duration=duracion_por_imagen)
                clip = clip.resize(resolucion)
                
                # Añadir efectos según formato
                clip = clip.fx(vfx.fadein, 0.5).fx(vfx.fadeout, 0.5)
                clips.append(clip)
                
            except Exception as e:
                print(f"    ❌ Error: {e}")
        else:
            print(f"    ⚠️ No se encontró imagen")
        
        time.sleep(0.3)
    
    if len(clips) == 0:
        print("\n❌ No se pudo descargar ninguna imagen")
        return None
    
    # 5. Unir clips
    print(f"\n🎬 Montando video con {len(clips)} imágenes...")
    video = concatenate_videoclips(clips, method="compose")
    
    # 6. Añadir audio
    print("🔊 Sincronizando audio...")
    video = video.set_audio(audio_clip)
    
    # 7. Renderizar
    output_path = os.path.join(config['output_folder'], nombre_salida)
    print(f"\n💾 Renderizando video... (puede tomar unos segundos)")
    
    video.write_videofile(output_path, 
                         fps=fps, 
                         codec='libx264', 
                         audio_codec='aac',
                         verbose=False,
                         logger=None)
    
    print(f"\n" + "="*60)
    print(f"🎉 ¡VIDEO CREADO CON ÉXITO!")
    print(f"📁 Ubicación: {output_path}")
    print(f"📏 Duración: {video.duration:.1f} segundos")
    print(f"📐 Formato: {tipo_formato.upper()}")
    print(f"🖼️ Imágenes usadas: {len(clips)}")
    print(f"🔊 Audio: Incluido")
    print("="*60)
    
    return output_path

# ============================================================
# 5. PIPELINE COMPLETO
# ============================================================

def crear_video_desde_tema(tema, duracion_minutos=2, tipo_formato="normal"):
    """Pipeline completo: genera guion y crea video"""
    
    print("\n" + "="*60)
    print("🤖 BOT AUTOMÁTICO DE VIDEOS")
    print("="*60)
    print(f"🎯 Tema: {tema}")
    print(f"⏱️ Duración objetivo: {duracion_minutos} minutos")
    print(f"📐 Formato: {tipo_formato.upper()}")
    
    # Generar guion
    guion = generar_guion_estructurado(tema, duracion_minutos, tipo_formato)
    
    # Mostrar vista previa
    print("\n📄 VISTA PREVIA DEL GUION:")
    print("-" * 50)
    print(guion[:400] + "..." if len(guion) > 400 else guion)
    print("-" * 50)
    
    # Preguntar si continuar
    respuesta = input("\n¿Continuar con la creación del video? (s/n): ")
    if respuesta.lower() != 's':
        print("❌ Proceso cancelado")
        return None
    
    # Guardar guion
    guardar_guion(guion)
    
    # Crear video
    nombre_video = f"video_{tema.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
    resultado = crear_video(guion, nombre_video, tipo_formato)
    
    return resultado

# ============================================================
# 6. MODO INTERACTIVO MEJORADO
# ============================================================

def modo_interactivo():
    """Modo interactivo para generar videos con opciones"""
    print("\n" + "="*60)
    print("🎬 BOT AUTOMÁTICO DE VIDEOS - MODO INTERACTIVO")
    print("="*60)
    
    while True:
        print("\n📌 Opciones:")
        print("  1. Generar video desde una idea")
        print("  2. Salir")
        
        opcion = input("\nSelecciona una opción (1/2): ")
        
        if opcion == "2":
            print("👋 ¡Hasta luego!")
            break
        
        if opcion == "1":
            tema = input("\n💡 Escribe el tema del video: ")
            if not tema.strip():
                print("❌ Tema no válido")
                continue
            
            # Seleccionar formato
            print("\n📐 Selecciona el formato del video:")
            print("  1. YouTube Shorts (vertical, 9:16, máximo 60s)")
            print("  2. Video normal (horizontal, 16:9)")
            
            formato_opcion = input("\nSelecciona formato (1/2): ")
            tipo_formato = "shorts" if formato_opcion == "1" else "normal"
            
            # Seleccionar duración
            if tipo_formato == "shorts":
                print("\n⏱️ Duración para Shorts (máximo 60 segundos):")
                print("  1. 30 segundos")
                print("  2. 45 segundos")
                print("  3. 60 segundos")
                
                duracion_opcion = input("\nSelecciona duración (1/2/3): ")
                if duracion_opcion == "1":
                    duracion_minutos = 0.5
                elif duracion_opcion == "2":
                    duracion_minutos = 0.75
                else:
                    duracion_minutos = 1
            else:
                print("\n⏱️ Duración en minutos:")
                print("  1. 2 minutos")
                print("  2. 3 minutos")
                print("  3. 5 minutos")
                print("  4. 10 minutos")
                print("  5. Personalizar")
                
                duracion_opcion = input("\nSelecciona duración (1/2/3/4/5): ")
                if duracion_opcion == "1":
                    duracion_minutos = 2
                elif duracion_opcion == "2":
                    duracion_minutos = 3
                elif duracion_opcion == "3":
                    duracion_minutos = 5
                elif duracion_opcion == "4":
                    duracion_minutos = 10
                else:
                    try:
                        duracion_minutos = float(input("Minutos: "))
                        duracion_minutos = max(1, min(duracion_minutos, 30))
                    except:
                        duracion_minutos = 2
            
            crear_video_desde_tema(tema, duracion_minutos, tipo_formato)

# ============================================================
# 7. EJECUCIÓN PRINCIPAL
# ============================================================

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        # Modo línea de comandos con argumentos
        # Ejemplo: python3 bot_automatico_completo.py "tema" shorts 2
        tema = sys.argv[1]
        tipo_formato = sys.argv[2] if len(sys.argv) > 2 else "normal"
        duracion = float(sys.argv[3]) if len(sys.argv) > 3 else 2
        crear_video_desde_tema(tema, duracion, tipo_formato)
    else:
        # Modo interactivo
        modo_interactivo()
