import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import qrcode
from PIL import Image, ImageTk
import os
from datetime import datetime

class GeneradorQRGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Generador de Códigos QR")
        self.root.geometry("500x400")

        self.setup_ui()

    def setup_ui(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # URL
        ttk.Label(main_frame, text="URL:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.url_entry = ttk.Entry(main_frame, width=50)
        self.url_entry.grid(row=0, column=1, columnspan=2, pady=5, padx=(5, 0))

        # Nombre archivo
        ttk.Label(main_frame, text="Nombre archivo:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.nombre_entry = ttk.Entry(main_frame, width=30)
        self.nombre_entry.grid(row=1, column=1, pady=5, padx=(5,0))
        ttk.Button(main_frame, text="Examinar", command=self.seleccionar_directorio).grid(row=1, column=2, padx=(5,0))

        # Tamaño
        ttk.Label(main_frame, text="Tamaño:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.tamanio_var = tk.StringVar(value="10")
        ttk.Spinbox(main_frame, from_=1, to=40, textvariable=self.tamanio_var, width=5).grid(row=2, column=1, sticky=tk.W, pady=5, padx=(5,0))

        # Borde
        ttk.Label(main_frame, text="Borde:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.borde_var = tk.StringVar(value="4")
        ttk.Spinbox(main_frame, from_=1, to=10, textvariable=self.borde_var, width=5).grid(row=3, column=1, sticky=tk.W, pady=5, padx=(5,0))

        # Botón generar
        ttk.Button(main_frame, text="Generar QR", command=self.generar_qr).grid(row=4, column=0, columnspan=3, pady=20)

        # Vista previa
        self.preview_label = ttk.Label(main_frame, text="Vista previa aparecerá aquí")
        self.preview_label.grid(row=5, column=0, columnspan=3, pady=10)

        # Configurar expansión
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

    def seleccionar_directorio(self):
        directorio = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
        )
        if directorio:
            self.nombre_entry.delete(0, tk.END)
            self.nombre_entry.insert(0, directorio)
    
    def generar_qr(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Por favor ingresa una URL")
            return
        
        # Asegurar que la URL tenga protocolo
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url

        try:
            tamanio = int(self.tamanio_var.get())
            borde = int(self.borde_var.get())

            # Generar QR
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=tamanio,
                border=borde,
            )
            qr.add_data(url)
            qr.make(fit=True)

            img = qr.make_image(fill_color="black", back_color="white")

            # Mostrar vista previa
            img_preview = img.resize((200, 200), Image.Resampling.LANCZOS)
            img_tk = ImageTk.PhotoImage(img_preview)
            self.preview_label.configure(image=img_tk)
            self.preview_label.image = img_tk

            # Guardar archivo
            nombre_archivo = self.nombre_entry.get().strip()
            if not nombre_archivo:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                nombre_archivo = f"qr_{timestamp}.png"

            img.save(nombre_archivo)
            messagebox.showinfo("Éxito", f"Código QR guardado como: {nombre_archivo}")
        
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar QR: {e}")

# Para usar la interfaz gráfica
if __name__ == "__main__":
    root = tk.Tk()
    app = GeneradorQRGUI(root)
    root.mainloop()
