# notebook/updates.py
from connect import db
from pymongo import UpdateOne

libros = db.libros

# update_one: aumentar stock en 1 para un título
print('--- UPDATE ONE (Don Quijote +1 stock) ---')
res = libros.update_one({'titulo': 'Don Quijote'}, {'$inc': {'stock': 1}})
print('Coincidencias:', res.matched_count, '| Modificados:', res.modified_count)

# update_many: agregar campo 'disponible' a todos los documentos
print('\n--- UPDATE MANY (disponible = True en todos) ---')
res2 = libros.update_many({}, {'$set': {'disponible': True}})
print('Coincidencias:', res2.matched_count, '| Modificados:', res2.modified_count)

# replace_one: reemplazar documento completo (cuidado con _id)
print('\n--- REPLACE ONE (reemplazar Don Quijote) ---')
nuevo = {'titulo': 'Don Quijote — edición nueva', 'autor': 'Cervantes', 'anio': 1605}
res3 = libros.replace_one({'titulo': 'Don Quijote'}, nuevo)
print('Coincidencias:', res3.matched_count, '| Modificados:', res3.modified_count)

# Bulk write (varios updates)
print('\n--- BULK WRITE ---')
operations = [
    UpdateOne({'titulo': 'A'}, {'$set': {'stock': 5}}),
]
res_bulk = libros.bulk_write(operations)
print('Bulk write ejecutado. Modificados:', res_bulk.modified_count)