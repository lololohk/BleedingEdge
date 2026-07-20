from dotenv import load_dotenv
import os

load_dotenv()

# Discord
TOKEN = os.getenv("TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID", "1522624081143402647"))

# Владельцы бота
OWNER_ID = int(os.getenv("OWNER_ID", "0"))
SECOND_OWNER_ID = int(os.getenv("SECOND_OWNER_ID", "0"))

# Администраторы бота
OWNER_IDS = [
    OWNER_ID,
    SECOND_OWNER_ID
]

# Пароль для админ-панели
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "BleedingEdge2026")

# База данных
DATABASE = "database/database.db"

# Цвета Embed
EMBED_COLOR = 0xFF4D8D
SUCCESS_COLOR = 0x57F287
ERROR_COLOR = 0xED4245
WARNING_COLOR = 0xFEE75C

# Семья
MAX_CHILDREN = 10
START_LOVE = 0

# Бот
BOT_NAME = "Bleeding Edge"
BOT_FOOTER = "Bleeding Edge • Family System"