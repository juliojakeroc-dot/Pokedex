import tkinter as tk
import requests
from tkinter import messagebox
from PIL import Image, ImageTk # Necesitaremos instalar 'Pillow' en Thonny
import urllib.request
import io
def confirmar_salida():
   mensaje = messagebox.askyesno("Salir", "Seguro que desea salir")
   if mensaje:
    ventana.destroy()
def buscar_pokemon():
    try:
        nombre = entrada.get().lower()
        url = f"https://pokeapi.co/api/v2/pokemon/{nombre}"
        respuesta = requests.get(url)
        if respuesta.status_code == 200:
            datos = respuesta.json()
             # 1. Extraer nombre e ID
            info_texto = f"Nombre: {datos['name'].capitalize()} | ID: {datos['id']}"
            etiqueta_info.config(text=info_texto)
            # 2. PROCESAR LA IMAGEN
            url_imagen = datos['sprites']['front_default']
        
            # Descargamos la imagen de internet
            with urllib.request.urlopen(url_imagen) as u:
                raw_data = u.read()
                  # La convertimos a un formato que Tkinter entienda
                imagen_pil = Image.open(io.BytesIO(raw_data))
                imagen_final = ImageTk.PhotoImage(imagen_pil.resize((200, 200))) # Ajustamos tamaño
                # Actualizamos la etiqueta de la imagen
                panel_imagen.config(image=imagen_final)
                panel_imagen.image = imagen_final # Guardamos referencia para que no desaparezca
        else:
            etiqueta_info.config(text="Error: Pokémon no encontrado")
    except requests.exceptions.ConnectionError:
        etiqueta_info.config(text="Error: Revisa tu conexión a internet")
    except Exception as e:
        etiqueta_info.config(text="Error inesperado o nombre mal escrito")

# --- INTERFAZ GRÁFICA ---
ventana = tk.Tk()
ventana.title("Mi Pokedex Real")
ventana.geometry("400x500")
tk.Label(ventana, text="Escribe un Pokémon:", font=("Arial", 12)).pack(pady=10)
entrada = tk.Entry(ventana, font=("Arial", 14))
entrada.pack(pady=5)
btn_buscar = tk.Button(ventana, text="¡BUSCAR!", command=buscar_pokemon, bg="red", fg="white")
btn_buscar.pack(pady=10)
# Aquí se mostrará la información
etiqueta_info = tk.Label(ventana, text="", font=("Arial", 12, "bold"))
etiqueta_info.pack(pady=10)
# Aquí se mostrará la imagen
panel_imagen = tk.Label(ventana)
panel_imagen.pack(pady=10)
btn_salir = tk.Button(ventana,text ="Salir", command = confirmar_salida)
btn_salir.pack(pady =20)
ventana.mainloop()
