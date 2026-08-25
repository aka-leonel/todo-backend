# To-Do Backend (FastAPI + PostgreSQL)

API RESTful para gestión de tareas con autenticación JWT simulada.

## Prerrequisitos (Windows 10)
* Python 3.10+ instalado (marcar "Add Python to PATH" durante la instalación).
* PostgreSQL corriendo localmente (vía PostgreSQL service o pgAdmin) con base de datos llamada `tododb`.
* Git.

## Pasos de Instalación y Ejecución

1. **Clonar el repositorio:**
```bash
git clone https://github.com/aka-leonel/todo-backend.git
cd todo-backend
```

2. **Crear y activar entorno virtual (PowerShell / CMD):**
```bash
python -m venv venv
.\venv\Scripts\activate
```

3. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

4. **Configurar la base de datos PostgreSQL:**
Hay que tener instalado PosgreSQL y pgAdmin. Ejecuta en pgAdmin:
```sql
CREATE DATABASE tododb;
```
En la carpeta crea un archivo .env con usuario y pass:
```
DATABASE_URL=postgresql://TU_USUARIO:TU_PASSWORD@localhost:5432/tododb
```

5. Iniciar el servidor:
```bash
uvicorn app.main:app --reload
```
