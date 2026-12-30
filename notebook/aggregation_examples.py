# notebook/aggregation_examples.py
from connect import db

libros = db.libros

# 1) Agrupar por autor y contar libros
print('--- 1) LIBROS POR AUTOR ---')
pipeline = [
    {'$group': {'_id': '$autor', 'count': {'$sum': 1}}},
    {'$sort': {'count': -1}}
]
for doc in libros.aggregate(pipeline):
    print(doc)

# 2) Unwind (desanidar arrays) y agrupar por categoría
print('\n--- 2) LIBROS POR CATEGORÍA ---')
pipeline = [
    {'$unwind': '$categorias'},
    {'$group': {'_id': '$categorias', 'count': {'$sum': 1}}},
    {'$sort': {'count': -1}}
]
for doc in libros.aggregate(pipeline):
    print(doc)

# 3) $lookup para join con colección 'editores'
print('\n--- 3) JOIN CON EDITORES ($lookup) ---')
pipeline = [
    {'$lookup': {
        'from': 'editores',
        'localField': 'editor_id',
        'foreignField': '_id',
        'as': 'editor_info'
    }},
    {'$unwind': {'path': '$editor_info', 'preserveNullAndEmptyArrays': True}},
    {'$project': {'titulo': 1, 'editor_info.nombre': 1}}
]
for doc in libros.aggregate(pipeline):
    print(doc)