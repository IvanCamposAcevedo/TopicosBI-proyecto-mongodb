# 📖 Proyecto MongoDB – Gestión de Biblioteca con Python y GitHub

## 📌 Descripción General
Este proyecto académico aplica los principios de las bases de datos NoSQL integrando **MongoDB** y **Python** a través de la librería **PyMongo**. Mediante el caso práctico de una biblioteca (`biblioteca27`), se gestionan las colecciones `libros` y `editores` para implementar operaciones CRUD, consultas avanzadas, manejo de arreglos y documentos embebidos, creación de índices, pipelines de agregación y visualización de datos.

Además, se aplican buenas prácticas de desarrollo utilizando Visual Studio Code, entornos virtuales y control de versiones con Git y GitHub.

## 🎯 Objetivo General
Construir un entorno práctico que permita dominar el uso de MongoDB desde Python—desde la conexión básica hasta el análisis con agregaciones y gráficos—integrando flujos de trabajo con Git y GitHub.

## 🧰 Tecnologías y Herramientas
- Python
- PyMongo
- MongoDB Community Server / MongoDB Atlas
- Python-dotenv
- Pandas y Matplotlib
- Jupyter Notebook / Visual Studio Code
- Git y GitHub

## 🗂️ Estructura del Proyecto
```text
TopicosBI-proyecto-mongodb/
│
├── data/
│   └── sample_data.json          # Muestra con 24 libros y 6 editores
│
├── notebook/
│   ├── advanced_queries.py       # Operadores lógicos y filtros avanzados
│   ├── aggregation_examples.py   # Pipelines de agregación y $lookup
│   ├── arrays_and_embedded.py    # Consultas en arreglos y documentos embebidos
│   ├── connect.py                # Conexión a MongoDB (local / Atlas)
│   ├── deletes.py                # Eliminación de documentos
│   ├── indexes_and_perf.py       # Índices y análisis de rendimiento
│   ├── inserts.ipynb             # Inserción de documentos
│   ├── reads.py                  # Consultas de lectura
│   ├── sort_limit_count.py       # Ordenamiento, límites y conteo
│   └── updates.py                # Actualización de documentos
│
├── notebooks/
│   └── tutorial_mongodb.ipynb    # Notebook interactivo con pandas y gráficos
│
├── .env.example                  # Plantilla de variables de entorno
├── .gitignore                    # Exclusiones de Git (.env, myenv, etc.)
├── LICENSE.txt                   # Licencia del repositorio
├── README.md                     # Documentación principal
└── requirements.txt              # Dependencias del proyecto
```

## 🔧 Desarrollo del Proyecto
1. **Entorno de trabajo:** Configuración en VS Code con entorno virtual (`myenv`), archivos `.env`, `.env.example`, `.gitignore` y `requirements.txt`.
2. **Conexión a MongoDB:** Soporte para instancia local (`mongodb://localhost:27017`) y en la nube (MongoDB Atlas) usando variables de entorno.
3. **Base de datos y colecciones:** Trabajo sobre `biblioteca27` con las colecciones `libros` y `editores`.
4. **Inserción (CREATE):** Registro de uno o varios documentos desde `notebook/inserts.ipynb` mediante `insert_one()` e `insert_many()`.
5. **Lectura (READ):** Búsquedas con `find()` y `find_one()`, aplicando filtros por autor, año y operadores de comparación.
6. **Actualización (UPDATE):** Modificación de registros usando `update_one()`, `update_many()`, `replace_one()` y `bulk_write()`.
7. **Eliminación (DELETE):** Borrado controlado con `delete_one()` y `delete_many()`.
8. **Consultas avanzadas:** Uso de operadores lógicos (`$and`, `$or`, `$not`, `$nor`), consultas sobre arrays y documentos embebidos (`$all`, `$size`, `$elemMatch`), más `sort()`, `limit()`, `skip()` y `count_documents()`.
9. **Índices y rendimiento:** Creación de índices simples, compuestos, multikey y únicos, apoyados con `explain()`.
10. **Agregaciones:** Pipelines con `$group`, `$sort`, `$unwind`, `$lookup` y `$project`.
11. **Exploración y datos de ejemplo:** Tutorial interactivo en `notebooks/tutorial_mongodb.ipynb` con `pandas` y `matplotlib`, junto al respaldo `data/sample_data.json`.

## ⚡ Instalación y Ejecución

1. **Clonar el repositorio**
   ```bash
   git clone <URL_DE_TU_REPOSITORIO>
   cd TopicosBI-proyecto-mongodb
   ```

2. **Crear el entorno virtual**
   ```bash
   python -m venv myenv
   ```

3. **Activar el entorno virtual**
   - **Git Bash (Windows):**
     ```bash
     source myenv/Scripts/activate
     ```
   - **PowerShell (Windows):**
     ```powershell
     .\myenv\Scripts\Activate.ps1
     ```
   - **CMD (Windows):**
     ```cmd
     myenv\Scripts\activate.bat
     ```

4. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configurar variables de entorno**
   Crea un archivo `.env` en la raíz del proyecto tomando como base `.env.example`:
   ```env
   MONGODB_URI=mongodb://localhost:27017
   MONGODB_URI_ATLAS=
   MONGODB_NAME=biblioteca27
   ```
   *(No subas el archivo `.env` a GitHub).*

6. **Ejecutar los ejemplos**
   - Abre `notebook/inserts.ipynb` en VS Code o Jupyter para insertar los documentos iniciales.
   - Ejecuta los scripts dentro de `notebook/`, por ejemplo:
     ```bash
     python notebook/reads.py
     ```
   - Explora el paso a paso y los gráficos en `notebooks/tutorial_mongodb.ipynb` seleccionando el kernel de `myenv`.

7. **Cargar datos de ejemplo (`data/sample_data.json`)**
   ```python
   import json
   from notebook.connect import db

   with open("data/sample_data.json", "r", encoding="utf-8") as f:
       datos = json.load(f)

   db.editores.insert_many(datos["editores"])
   db.libros.insert_many(datos["libros"])
   print("Datos cargados correctamente")
   ```

## ⚠️ Consideraciones
- Asegúrate de tener **MongoDB Community Server** activo si usas conexión local, o una URI válida con permisos de red si usas **MongoDB Atlas**.
- Verifica siempre los filtros antes de ejecutar operaciones de actualización o eliminación.
- Mantén el archivo `.env` y la carpeta `myenv/` fuera del control de versiones.

## 🎓 Información del Autor
- **Autor:** Ivan Campos Acevedo
- **Institución:** Universidad Nacional de Cajamarca
- **Carrera:** Ingeniería de Sistemas
- **Curso:** Tópicos Especiales en Inteligencia de Negocios
- **Año:** 2026

## 📄 Licencia
Este proyecto está bajo la licencia detallada en el archivo [LICENSE.txt](LICENSE.txt).

