from typing import Literal, Optional, List
from app.mongodb.sync.config import get_mongo_client
from app.config import MONGO_DB
import logging

logger = logging.getLogger(__name__)

class MongoDBSchema:
    # !@# WIP - Needs to be completed in detail
    class Users:
        email: str
        hash: str
        role: Literal['user', 'admin']
        name: str
        active: Literal['true', 'false']
        createdAt: int
        lastLoginAt: Optional[int] = None
        imageUrl: Optional[str] = None
        organization: Optional[List[str]] = None

MONGODB_BLUEPRINT = [
    # {
    #     'database': 'hackathon-platform',
    #     'collection': 'users',
    #     'schema': MongoDBSchema.Users,
    #     'indexes': [
    #         {'fields': ['email', 'hash'], 'unique': True},  # Primary
    #         {'fields': ['email'], 'unique': True},
    #         {'fields': ['hash'], 'unique': True}
    #     ],
    #     'primaryKey': ['email', 'hash']
    # }
]

def getMongoDBCollectionBlueprint(dbname: str, collectionname: str):
    for blueprint in MONGODB_BLUEPRINT:
        if blueprint['database'] == dbname and blueprint['collection'] == collectionname:
            return blueprint
    return None

def initMongoDBIndexes():
    # Initialize MongoDB connection
    mongoDbConnection = get_mongo_client()

    for blueprint in MONGODB_BLUEPRINT:
        cursor = mongoDbConnection[blueprint['database']][blueprint['collection']]
        
        # Create indexes
        for index in blueprint['indexes']:
            cursor.create_index(index['fields'], unique=index['unique'])
        
        # Optionally, you can log the creation of indexes
        logger.info(f"Indexes created for collection: {blueprint['collection']}")

    logger.info('MongoDB indexes created successfully.')
