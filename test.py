from config.settings import Config
from config.database import get_db
print(Config.DB_HOST)
print(Config.DB_NAME)

conn = get_db()