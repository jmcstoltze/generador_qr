# Generador de Códigos

Un generador de códigos QR para direcciones web con características avanzadas y códigos permanentes.

## 🚀 Características

- ✅ Generación de QR permanentes (sin caducidad)
- 🎨 Personalización de colores y tamaño
- 📁 Organización automática en carpetas
- 🖥️ Interfaz de línea de comandos y gráfica
- 🔒 Alta corrección de errores (ERROR_CORRECT_H)

## 📦 Instalación

1. **Clonar el repositorio:**
```bash
git clone <tu-repositorio>
cd generador_qr
```

2. **Crear y activar entorno virtual:**
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

## 🎯 Uso

1. **Desde línea de comandos:**
```bash
# Uso básico
python -m src.generador_qr https://www.ejemplo.com

# Con opciones personalizadas
python -m src.generador_qr https://github.com -o github_qr.png -s 15 -b 2

# Con colores personalizados
python -m src.generador_qr https://google.com --color blue --fondo lightgray
```

2. **Opciones disponibles:**

- -o, --output: Nombre del archivo de salida
- -s, --size: Tamaño del QR (1-40)
- -b, --border: Tamaño del borde (1-10)
- --color: Color del código QR
- --fondo: Color de fondo

## 📁 Estructura del proyecto

generador_qr/
├── src/
│   ├── generador_qr.py    # Lógica principal
│   └── gui.py            # Interfaz gráfica
├── codigos_qr/           # QR generados
├── requirements.txt
└── README.md

## Probar el proyecto

1. **Con generador_qr.py:**

```bash
# Asegúrate de estar en la carpeta principal
cd generador_qr

# Activar entorno virtual (si no está activo)
source .venv/bin/activate  # Linux/Mac
# o
.venv\Scripts\activate     # Windows

# Probar el generador
python -m src.generador_qr https://github.com

# Verificar que se creó el QR en la carpeta codigos_qr/
ls codigos_qr/
```

2. **Con gui.py:**
```bash
# Asegúrate de estar en la carpeta principal del proyecto
cd generador_qr

# Activa el entorno virtual (si no está activo)
# Windows:
.venv\Scripts\activate

# Linux/Mac:
source .venv/bin/activate

# Ejecuta el archivo GUI directamente
python src/gui.py
