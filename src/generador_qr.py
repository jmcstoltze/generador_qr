import qrcode
import os
from datetime import datetime
import argparse

class GeneradorQR:
    def __init__(self, output_dir="../codigos_qr"):
        self.output_dir = output_dir
        self.crear_directorio()

    def crear_directorio(self):
        """Crea el directorio de salida si no existe"""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def generar_qr(self, url, nombre_archivo=None, tamanio=10, borde=4, color="black", fondo="white"):
        """
        Genera un código QR para una URL

        Args
            url (str): La dirección web para codificar
            nombre_archivo (str): Nombre del archivo (opcional)
            tamaño (int): Tamaño del borde
            color (str): Color del código
            fondo (str): Color de fondo
        """
        try:
            # Configurar el código QR
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=tamanio,
                border=borde,
            )

            # Añadir la URL
            qr.add_data(url)
            qr.make(fit=True)

            #Crear la imagen
            img = qr.make_image(fill_color=color, back_color=fondo)

            # Generar nombre de archivo si no proporciona
            if not nombre_archivo:
                # Crear nombre basado en dominio y fecha
                dominio = url.split('//')[-1].split('/')[0].replace('.', '_')

                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                nombre_archivo = f"qr_{dominio}_{timestamp}.png"
            else:
                # Asegurar que tenga extensión .png
                if not nombre_archivo.lower().endswith('.png'):
                    nombre_archivo += '.png'

            # Ruta completa del archivo
            ruta_completa = os.path.join(self.output_dir, nombre_archivo)

            # Guardar la imagen
            img.save(ruta_completa)

            print(f"Código QR generado exitosamente: {ruta_completa}")
            print(f"URL codificada: {url}")
            print(f"Tamaño: {tamanio}px, Borde: {borde}px")

            return ruta_completa

        except Exception as e:
            print(f"Error al generar el código QR: {e}")

def main():
    parser = argparse.ArgumentParser(
        description="Generador de códigos QR para URLs",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
    python -m src.generador_qr https://www.ejemplo.com
    python -m src.generador_qr https://github.com -o github_qr.png -s 15 -b 2
    python -m src.generador_qr https:google.com --color blue --fondo yellow
        """
    )

    parser.add_argument("url", help="URL para generar el código QR")
    parser.add_argument("-o", "--output", help="Nombre del archivo de salida")
    parser.add_argument("-s", "--size", type=int, default=10, help="Tamaño del QR (1-40)")
    parser.add_argument("-b", "--border", type=int, default=4, help="Tamaño del borde")
    parser.add_argument("--color", default="black", help="Color del código (default: black)")
    parser.add_argument("--fondo", default="white", help="Color de fondo (default: white)")

    args = parser.parse_args()

    # Crear generador
    generador = GeneradorQR()
    generador.generar_qr(
        url=args.url,
        nombre_archivo=args.output,
        tamanio=args.size,
        borde=args.border,
        color=args.color,
        fondo=args.fondo
    )

if __name__ == "__main__":
    main()
    