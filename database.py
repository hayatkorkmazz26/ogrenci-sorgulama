"""MongoDB bağlantısı. DB/collection ilk yazma işlemiyle oluşur."""
import os
from pymongo import MongoClient

# Varsayılan yerel sunucu. İsteğe bağlı olarak MONGODB_URI ortam değişkeni kullanılır.
MONGO_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=3000)
db = client["okul_lab"]
collection = db["ogrenciler"]


def baglantiyi_kontrol_et():
    """Sunucuya gerçekten ulaşılabildiğini doğrula."""
    client.admin.command("ping")


if __name__ == "__main__":
    try:
        baglantiyi_kontrol_et()
        print("MongoDB hazır.")
    except Exception as hata:
        print("MongoDB bağlantı hatası:", hata)
        raise SystemExit(1)
