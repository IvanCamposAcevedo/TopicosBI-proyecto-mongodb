# notebook/advanced_queries.py
from connect import db

libros = db.libros

# $and implícito
print('--- $AND IMPLÍCITO (Cervantes y año <= 1615) ---')
for doc in libros.find({'autor': 'Cervantes', 'anio': {'$lte': 1615}}):
    print(doc)

# $or
print('\n--- $OR (Cervantes o año >= 1900) ---')
for doc in libros.find({'$or': [{'autor': 'Cervantes'}, {'anio': {'$gte': 1900}}]}):
    print(doc)

# $not
print('\n--- $NOT (año NO >= 2000) ---')
for doc in libros.find({'anio': {'$not': {'$gte': 2000}}}):
    print(doc)

# $nor
print('\n--- $NOR (ni año < 1500 ni stock == 0) ---')
for doc in libros.find({'$nor': [{'anio': {'$lt': 1500}}, {'stock': 0}]}):
    print(doc)