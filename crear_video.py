import os
import json
import requests
from collections import Counter
import time
import re
import random
from moviepy.editor import *
from gtts import gTTS

# Cargar configuración
with open('config.json', 'r') as f:
    config = json.load(f)

# Crear carpetas
os.makedirs(config['output_folder'], exist_ok=True)
os.makedirs(config['temp_folder'], exist_ok=True)

def extraer_keywords(texto):
    """Extrae palabras clave del texto"""
    texto_limpio = re.sub(r'[^\w\s]', '', texto.lower())
    palabras = texto_limpio.split()
    
    stop_words = {'el', 'la', 'los', 'las', 'un', 'una', 'de', 'y', 'o', 'pero', 
                  'es', 'son', 'fue', 'para', 'por', 'con', 'sin', 'sobre', 'del',
                  'que', 'los', 'las', 'muy', 'más', 'menos', 'si', 'no', 'ya'}
    
    keywords = [p for p in palabras if len(p) > 3 and p not in stop_words]
    keyword_counts = Counter(keywords)
    
    resultado = [kw for kw, _ in keyword_counts.most_common(6)]
    if not resultado:
        resultado = palabras[:6]
    return resultado

def buscar_imagenes(keyword):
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

def generar_audio(texto, idioma='es'):
    """Genera audio a partir del texto"""
    print("🎤 Generando audio narrado...")
    try:
        tts = gTTS(text=texto, lang=idioma, slow=False)
        audio_path = os.path.join(config['temp_folder'], 'narracion.mp3')
        tts.save(audio_path)
        print(f"  ✅ Audio guardado")
        return audio_path
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return None

def crear_video(texto, nombre_salida="video_final.mp4"):
    """Crea video profesional completo"""
    
    print("\n" + "=" * 60)
    print("🎬 BOT PROFESIONAL DE VIDEOS")
    print("=" * 60)
    
    # 1. Generar audio
    audio_path = generar_audio(texto)
    if not audio_path:
        return None
    
    audio_clip = AudioFileClip(audio_path)
    duracion_total = audio_clip.duration
    print(f"📊 Duración total: {duracion_total:.1f} segundos")
    
    # 2. Extraer palabras clave
    print("\n📝 Analizando texto...")
    keywords = extraer_keywords(texto)
    print(f"🔑 Palabras clave: {', '.join(keywords)}")
    
    # 3. Calcular imágenes
    num_imagenes = min(len(keywords), 6)
    duracion_por_imagen = duracion_total / num_imagenes
    print(f"🖼️ Usando {num_imagenes} imágenes")
    print(f"⏱️ {duracion_por_imagen:.1f} segundos por imagen")
    
    # 4. Descargar y crear clips
    print("\n📸 Buscando imágenes...")
    clips = []
    
    for i in range(num_imagenes):
        kw = keywords[i]
        print(f"\n  [{i+1}/{num_imagenes}] '{kw}'")
        
        img_url = buscar_imagenes(kw)
        if img_url:
            ruta_img = os.path.join(config['temp_folder'], f"img_{i}.jpg")
            
            try:
                response = requests.get(img_url, timeout=15)
                with open(ruta_img, 'wb') as f:
                    f.write(response.content)
                print(f"    ✅ Imagen descargada")
                
                # Crear clip con efecto zoom
                clip = ImageClip(ruta_img, duration=duracion_por_imagen)
                clip = clip.resize(height=config['video_resolution'][1])
                
                # Añadir fade in/out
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
    print(f"\n💾 Renderizando video...")
    
    video.write_videofile(output_path, 
                         fps=24, 
                         codec='libx264', 
                         audio_codec='aac',
                         verbose=False,
                         logger=None)
    
    print(f"\n" + "=" * 60)
    print(f"🎉 ¡VIDEO CREADO CON ÉXITO!")
    print(f"📁 Ubicación: {output_path}")
    print(f"📏 Duración: {video.duration:.1f} segundos")
    print(f"🖼️ Imágenes: {len(clips)}")
    print(f"🔊 Audio: Incluido")
    print("=" * 60)
    
    # Limpiar temporales
    if not config['keep_temp_files']:
        for clip in clips:
            if hasattr(clip, 'filename') and clip.filename and os.path.exists(clip.filename):
                os.remove(clip.filename)
        if os.path.exists(audio_path):
            os.remove(audio_path)
    
    return output_path

# Script principal
if __name__ == "__main__":
    mi_guion = """
    Python es uno de los lenguajes de programación más populares del mundo. 
    Es fácil de aprender y muy versátil. Puedes usarlo para inteligencia artificial, 
    desarrollo web, análisis de datos y automatización de tareas.
    """
    
    resultado = crear_video(mi_guion, "mi_video_profesional.mp4")
    
    if resultado:
        print(f"\n💡 Para ver el video:")
        print(f"   xdg-open {resultado}")
