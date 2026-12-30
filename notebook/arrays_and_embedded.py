# notebook/arrays_and_embedded.py
from connect import db

libros = db.libros

# $all — contiene todas las categorías dadas
print('--- $ALL (novela e historia) ---')
for doc in libros.find({'categorias': {'$all': ['novela', 'historia']}}):
    print(doc)

# $size — arrays con longitud exacta
print('\n--- $SIZE (exactamente 2 categorías) ---')
for doc in libros.find({'categorias': {'$size': 2}}):
    print(doc)

# $elemMatch — filtro complejo en elementos del array
print('\n--- $ELEMMATCH (reseña de juan con puntos >= 4) ---')
for doc in libros.find({'reseñas': {'$elemMatch': {'usuario': 'juan', 'puntos': {'$gte': 4}}}}):
    print(doc)

# Documentos embebidos
# Buscar por nombre dentro de un subdocumento 'editor': {nombre: 'XYZ', direccion: {...}}
print('\n--- DOCUMENTO EMBEBIDO (editor.nombre = Santillana) ---')
for doc in libros.find({'editor.nombre': 'Santillana'}):
    print(doc)

# Expresiones regulares (búsqueda por título que empiece con La)
print('\n--- $REGEX (título que empieza con "La") ---')
for doc in libros.find({'titulo': {'$regex': '^La', '$options': 'i'}}):
    print(doc)