import os
from pymongo import MongoClient

MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')

try:
    client = MongoClient(MONGO_URI)
    db = client['agri_db']
    yield_collection = db['crop_yields']
except Exception as e:
    print(f"Error connecting to MongoDB: {e}")
    client = None
    db = None

def get_yield_data(filters=None):
    if db is None:
        return []

    query = {}
    if filters:
        if filters.get('state'):
            query['state'] = filters['state']
        if filters.get('crop'):
            query['crop'] = filters['crop']
        if filters.get('season'):
            query['season'] = filters['season']
        if filters.get('month'):
            query['month'] = filters['month']
        if filters.get('year'):
            try:
                query['year'] = int(filters['year'])
            except:
                pass
        if filters.get('district'):
            query['district'] = filters['district']

    cursor = yield_collection.find(query, {'_id': 0})
    return list(cursor)

def get_unique_filters():
    if db is None:
        return {'states': [], 'crops': [], 'seasons': [], 'months': [], 'years': [], 'districts': []}

    return {
        'states': sorted(yield_collection.distinct('state')),
        'crops': sorted(yield_collection.distinct('crop')),
        'seasons': sorted(yield_collection.distinct('season')),
        'months': ['January', 'February', 'March', 'April', 'May', 'June',
                    'July', 'August', 'September', 'October', 'November', 'December'],
        'years': sorted(yield_collection.distinct('year')),
        'districts': sorted(yield_collection.distinct('district'))
    }
