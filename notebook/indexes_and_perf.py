# notebook/indexes_and_perf.py
from connect import db

libros = db.libros

# Crear índice simple
print('--- ÍNDICE SIMPLE (titulo) ---')
print(libros.create_index('titulo'))

# Índice compuesto
print('\n--- ÍNDICE COMPUESTO (autor asc, anio desc) ---')
print(libros.create_index([('autor', 1), ('anio', -1)]))

# Índice en array (multikey) — MongoDB lo crea automáticamente si indexas un campo array
print('\n--- ÍNDICE MULTIKEY (categorias) ---')
print(libros.create_index('categorias'))

# Índice único (sparse=True permite documentos sin el campo isbn)
print('\n--- ÍNDICE ÚNICO (isbn) ---')
print(libros.create_index('isbn', unique=True, sparse=True))

# Eliminar índice
print('\n--- ELIMINAR ÍNDICE (titulo_1) ---')
libros.drop_index('titulo_1')
print('Índice titulo_1 eliminado.')

# Obtener índices actuales
print('\n--- INFORMACIÓN DE ÍNDICES ---')
print(libros.index_information())