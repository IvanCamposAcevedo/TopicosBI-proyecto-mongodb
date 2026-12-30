# notebook/sort_limit_count.py
from connect import db

libros = db.libros

# Ordenar por año descendente, saltar 2 y limitar a 5
print('--- ORDENAR (anio desc), SALTAR 2, LIMITAR 5 ---')
for doc in libros.find().sort('anio', -1).skip(2).limit(5):
    print(doc.get('titulo'), '-', doc.get('anio'))

# Contar documentos
print('\n--- CONTAR DOCUMENTOS (anio >= 1900) ---')
count = libros.count_documents({'anio': {'$gte': 1900}})
print('Cantidad:', count)