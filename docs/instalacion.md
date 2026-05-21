# Instalación del Proyecto

## Requisitos Previos

- Python 3.12 o superior
- Pip
- Visual Studio Code (Opcional)
- Git (Opcional)

# Clonación el Repositorio

## Comando

``git clone`` URL_DEL_PROYECTO

## Explicación

Permite ingresar al directorio principal
del proyecto desde la terminal.

# Crear Entorno Virtual

El entorno virtual permite instalar dependencias
sin afectar el Python global del sistema.

## Windows

Comando: ``python -m venv venv``

## Linux

Comando: ``python3 -m venv venv``

## macOS

Comando: ``python3 -m venv venv``

## Explicación

Este comando crea una carpeta llamada: ``venv``

La carpeta almacena: 

- Librerias
- Dependencias
- Configuración local de Python

# Activar Entorno Virtual

## Windows

``venv\Scripts\activate``

## Linux

``source venv/bin/activate``

## macOS

``source venv/bin/activate``

## Explicación

Activa el entorno virtual creado anteriormente.

Cuando el entorno virtual se activa correctamente,
la terminal mostrará algo similar a:

``(venv)``

al inicio de la línea de comandos.

# Actualizar Pip

## Windows

``python -m pip install --upgrade pip``

## Linux

``python3 -m pip install --upgrade pip``

## macOS

``python3 -m pip install --upgrade pip``

## Explicación

Actualiza el gestor de paquetes ``pip``
a la versión más reciente.

# Instalar Dependencias del Proyecto

## Comando General

``pip install -r requirements.txt``

## Explicación

Instala automáticamente todas las librerías
necesarias para ejecutar el proyecto.

Entre las principales dependencias se encuentran:

- Streamlit
- Pandas
- ReportLab
- Pytest
- MkDocs

# Instalar Manual de Dependencias

En caso de no utilizar ``requirements.txt``,
las dependencias pueden instalarse manualmente.

## Streamlit

``pip install streamlit``

### Función

Framework utilizado para crear
la interfaz web del sistema.

## Pandas

``pip install pandas``

### Función

Permite manipular tablas y datos.

## ReportLab

``pip install reportlab``

### Función

``Utilizado para generar reportes PDF.``

## Pytest

``pip install pytest``

### Función

Framework para pruebas automáticas.

## MkDocs

``pip install mkdocs``

### Función

Herramienta utilizada para crear
la documentación del proyecto.

## Material for MkDocs

``pip install mkdocs-material``

### Función

Tema visual profesional utilizado
en la documentación.

# Ejecutar la Aplicación

Comando: ``streamlit run app.py``


## Explicación

Ejecuta el sistema EduConnect LMS Pro
en un servidor local.

Normalmente la aplicación se abre en:

``http://localhost:8501``

# Ejecutar la Documentación

Comando: ``mkdocs serve``

## Explicación

Inicia un servidor local
para visualizar la documentación.

La documentación normalmente estará disponible en:

``http://127.0.0.1:8000/``

# Generar la Documentación Final

Comando: ``mkdocs build``


## Explicación

Genera una carpeta llamada:

site/

La carpeta contiene la documentación lista
para producción o despliegue.

# Ejecutar Pruebas del Sistema

Comando: ``pytest -v``

## Explicación

Ejecuta las pruebas automáticas
del proyecto y muestra resultados detallados.

# Guardar Dependencias del Proyecto

Comando: ``pip freeze > requirements.txt``

## Explicación

Guarda todas las dependencias instaladas
en el archivo `requirements.txt`.

Esto facilita la instalación del proyecto
en otros equipos.

# Desactivar Entorno Virtual

Comando: ``deactivate``

## Explicación

Cierra el entorno virtual activo
y retorna al entorno global del sistema.

# Detener Servidores Locales

Comando: ``Ctrl + C``

## Explicación

Detiene:

- Streamlit
- MkDocs
- Pytest en ejecución
- Otros procesos activos en terminal

# Pasos GitHub utilizados en este caso

## 1. Hacer fork del repositorio

Primero se realizó una bifurcación (`Fork`) del repositorio original hacia una cuenta personal de GitHub.

## 2. Clonar el repositorio desde Visual Studio Code

Se abrió Visual Studio Code y desde la terminal integrada se ejecutó el siguiente comando:

```bash
git clone https://github.com/mi-usuario/proyecto-notas.git
```

Después de clonar el repositorio, la carpeta del proyecto quedó disponible en el escritorio.

## 3. Crear el entorno virtual

```bash
python -m venv venv
```

Esto permite aislar las dependencias del proyecto.

## 4. Activar el entorno virtual

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

---

## 5. Instalar las dependencias

```bash
pip install -r requirements.txt
```

Con este comando se instalaron automáticamente todas las librerías necesarias del proyecto.

---

## 6. Ejecutar la aplicación

```bash
streamlit run app.py
```

Finalmente, la aplicación se abrió automáticamente en el navegador.
