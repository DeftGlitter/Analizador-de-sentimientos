# Analizador de Sentimientos en Tiempo Real

Este proyecto es una aplicación web interactiva que utiliza **Inteligencia Artificial** (Hugging Face) y **WebSockets** (Django Channels) para analizar el sentimiento de textos en tiempo real. 

El sistema clasifica el texto (en español, inglés y otros idiomas) en una escala del 1 al 5 y actualiza un dashboard visual al instante sin necesidad de recargar la página.

## Tecnologías utilizadas

* **Python 3.x**
* **Django**: Framework web principal.
* **Django Channels**: Para la comunicación bidireccional en tiempo real.
* **Hugging Face Transformers**: Modelo `nlptown/bert-base-multilingual-uncased-sentiment`.
* **Chart.js**: Para la visualización de datos en el frontend.
* **Bulma CSS**: Para un diseño limpio y responsivo.

##Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:
* Python
* Un entorno virtual (`venv`)
* Pip (gestor de paquetes de Python)

## Instalación y Configuración

1. **Clonar el proyecto o entrar en la carpeta:**
   ```bash
   cd "Analizador de sentimientos"


2. **Insertar el siguiente comando**
   ```pip install django channels[daphne] channels-redis transformers torch

3.**python manage.py migrate**

4.**python manage.py runserver**
