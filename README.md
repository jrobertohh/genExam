# 🧠 Generador Automático de Exámenes con IA

Este proyecto genera **exámenes de opción múltiple** con la API de OpenAI.  
Permite configurar el **tema**, el **número de preguntas** y el **número de opciones** por pregunta.  
El script también separa la **vista del alumno** (sin respuestas) y la **vista del profesor** (respuestas correctas).

---

## 🚀 Características
- Generación de preguntas y opciones con IA (endpoint de *completions* clásico).
- Separación de vistas:
  - **Alumno:** preguntas + opciones (sin respuestas).
  - **Profesor:** solo respuestas correctas (clave).
- Ejecución desde consola.

---

## 📦 Requisitos
- Python 3.8+
- Dependencias en `requirements.txt` (por ejemplo: `openai==0.28.1` si usas `openai.Completion.create(...)`).

---

## ⚙️ Instalación
```bash
python -m venv ~/.venvs/genExam
source ~/.venvs/genExam/bin/activate
pip install -r requirements.txt
