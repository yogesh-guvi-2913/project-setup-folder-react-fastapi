import os

ENVIRONMENT = os.getenv('ENV_TYPE', 'development')

# Custom Login Configurations
PASSWORD_SALT = os.getenv("PASSWORD_SALT")
TOKEN_SALT = os.getenv("TOKEN_SALT")

# Mongodb Configurations
MONGO_URI = os.getenv("MONGO_URI")
MONGO_PORT = int(os.getenv("MONGO_PORT"))
MONGO_DB = os.getenv("MONGO_DB")
REPORT_DB = os.getenv("REPORT_DB")
COMBINE_DB = os.getenv('COMBINE_DB', 'hackathon-platform-combineDb')
CHAT_DB = os.getenv('CHAT_DB', 'hackathon-platform-chats')

# Redis Configurations
REDIS_HOST = os.getenv("REDIS_HOST")
REDIS_PORT = int(os.getenv("REDIS_PORT"))