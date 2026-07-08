from app.database.db import Database
from app.notifier.telegram import TelegramNotifier
from app.stores.amazon import AmazonChecker

print("PS5 Sentinel Starting...")

db = Database()
db.create_tables()

TelegramNotifier.send("🚀 PS5 Sentinel Started")

AmazonChecker().check()

print("Finished.")