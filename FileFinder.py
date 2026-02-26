import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

# ---------------- CONFIGURACIÓN DE COLORES ----------------
# Opción 1: Crema y Azul Marino (Seleccionada por defecto)
COLOR_FONDO = "#FDFCF0"  # Crema suave
COLOR_TEXTO = "#002060"  # Azul Marino oscuro
COLOR_BOTON = "#003366"  # Azul Marino para el botón
COLOR_BOTON_TXT = "#FDFCF0"  # Texto claro para el botón
COLOR_RESALTADO = "#E6E6FA"  # Un color suave para el área de texto

# Opción 2: Azul Cielo y Pistacho (Si prefieres esta, descomenta estas líneas)
# COLOR_FONDO = "#E0F7FA"      # Azul Cielo muy suave
# COLOR_TEXTO = "#2E4A28"      # Verde oscuro para contraste
# COLOR_BOTON = "#93C572"      # Verde Pistacho
# COLOR_BOTON_TXT = "#FFFFFF"  # Blanco
# COLOR_RESALTADO = "#FFFFFF"  # Blanco

# ---------------- LÓGICA DEL PROGRAMA ----------------

# Lista completa de archivos esperados
archivos_esperados = [
    "9045094.pdf", "9045096.pdf", "9045100.pdf", "9045101.pdf", "9045105.pdf",
    "9045106.pdf", "9045107.pdf", "9045108.pdf", "9045109.pdf", "9045110.pdf",
    "9045112.pdf", "9045115.pdf", "9045116.pdf", "9045118.pdf", "9045119.pdf",
    "9045120.pdf", "9045122.pdf", "9045123.pdf", "9045124.pdf", "9045125.pdf",
    "9045126.pdf", "9045128.pdf", "9045129.pdf", "9045130.pdf", "9045131.pdf",
    "9045135.pdf", "9045137.pdf", "9045138.pdf", "9045139.pdf", "9045140.pdf",
    "9045141.pdf", "9045142.pdf", "9006375.pdf", "9006376.pdf", "9006377.pdf",
    "9006378.pdf", "9006379.pdf", "9006436.pdf", "9006437.pdf", "9006438.pdf",
    "9006439.pdf", "9006441.pdf", "9006442.pdf", "9006443.pdf", "9006444.pdf",
    "9006464.pdf", "9040973.pdf", "9006505.pdf", "9006543.pdf", "9006506.pdf",
    "9006507.pdf", "9006508.pdf", "9006509.pdf", "9006510.pdf", "9006511.pdf",
    "9006512.pdf", "9006513.pdf", "9006514.pdf", "9006515.pdf", "9006516.pdf",
    "9006518.pdf", "9006519.pdf", "9006520.pdf", "9006521.pdf", "9006522.pdf",
    "9006523.pdf", "9006524.pdf", "9006525.pdf", "9006526.pdf", "9006527.pdf",
    "9006528.pdf", "9006530.pdf", "9006531.pdf", "9006532.pdf", "9006533.pdf",
    "9006535.pdf", "9006536.pdf", "9006537.pdf", "9006539.pdf", "9006541.pdf",
    "9006542.pdf", "9032585.pdf", "9065166.pdf", "9003402.pdf", "9006452.pdf",
    "9034325.pdf", "9034326.pdf", "9045097.pdf", "9045099.pdf", "9045103.pdf",
    "9045111.pdf"
]


def seleccionar_carpeta():
    # Limpiar resultados anteriores
    area_resultados.config(state=tk.NORMAL)
    area_resultados.delete(1.0, tk.END)
    lbl_status.config(text="")

    carpeta = filedialog.askdirectory(title="Selecciona la carpeta a revisar")

    if carpeta:
        try:
            archivos_en_carpeta = os.listdir(carpeta)
            faltantes = [archivo for archivo in archivos_esperados if archivo not in archivos_en_carpeta]

            if faltantes:
                # Mostrar en pantalla
                area_resultados.insert(tk.END, f"Faltan {len(faltantes)} archivos:\n\n")
                for archivo in faltantes:
                    area_resultados.insert(tk.END, f"❌ {archivo}\n")

                # Crear archivo txt
                ruta_salida = os.path.join(carpeta, "faltantes.txt")
                with open(ruta_salida, "w", encoding="utf-8") as f:
                    f.write("Archivos faltantes detectados por findFile:\n")
                    for archivo in faltantes:
                        f.write(f"- {archivo}\n")

                lbl_status.config(text=f"Reporte guardado en: {ruta_salida}", fg=COLOR_TEXTO)
                messagebox.showwarning("Atención", f"Se encontraron {len(faltantes)} archivos faltantes.")
            else:
                area_resultados.insert(tk.END, "¡Excelente! Todos los archivos están presentes. ✅")
                lbl_status.config(text="Verificación completada con éxito.", fg="green")
                messagebox.showinfo("Éxito", "Todos los archivos están completos.")

        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error al leer la carpeta: {e}")
    else:
        lbl_status.config(text="Selección cancelada.", fg="gray")

    area_resultados.config(state=tk.DISABLED)  # Hacer texto de solo lectura


# ---------------- INTERFAZ GRÁFICA (GUI) ----------------

root = tk.Tk()
root.title("findFile - Verificador de Archivos")
root.geometry("500x600")
root.configure(bg=COLOR_FONDO)

# Título Principal
lbl_titulo = tk.Label(root, text="FileFinder", font=("Helvetica", 24, "bold"),
                      bg=COLOR_FONDO, fg=COLOR_TEXTO)
lbl_titulo.pack(pady=(30, 10))

# Instrucción
lbl_instruccion = tk.Label(root, text="Selecciona la carpeta para buscar los PDFs faltantes:",
                           font=("Arial", 11), bg=COLOR_FONDO, fg=COLOR_TEXTO)
lbl_instruccion.pack(pady=5)

# Botón de Acción
btn_buscar = tk.Button(root, text="📂 SELECCIONAR CARPETA", command=seleccionar_carpeta,
                       font=("Arial", 12, "bold"), bg=COLOR_BOTON, fg=COLOR_BOTON_TXT,
                       activebackground=COLOR_TEXTO, activeforeground="white",
                       padx=20, pady=10, borderwidth=0, cursor="hand2")
btn_buscar.pack(pady=20)

# Área de Resultados (Con Scrollbar)
frame_resultados = tk.Frame(root, bg=COLOR_FONDO)
frame_resultados.pack(padx=30, pady=10, fill=tk.BOTH, expand=True)

area_resultados = scrolledtext.ScrolledText(frame_resultados, width=40, height=15,
                                            font=("Consolas", 10), bg=COLOR_RESALTADO,
                                            fg=COLOR_TEXTO, state=tk.DISABLED)
area_resultados.pack(fill=tk.BOTH, expand=True)

# Barra de estado inferior
lbl_status = tk.Label(root, text="Esperando acción...", font=("Arial", 9, "italic"),
                      bg=COLOR_FONDO, fg="gray", wraplength=450)
lbl_status.pack(side=tk.BOTTOM, pady=20)

# Iniciar Loop
root.mainloop()