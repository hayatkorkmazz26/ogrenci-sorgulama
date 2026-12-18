"""Dersin 8 kurgusal öğrenci kaydını koddan oluşturur."""
from pymongo.errors import PyMongoError
from database import collection, baglantiyi_kontrol_et

VERILER = [
    ("24001", "Ayşe Yılmaz", "Yazılım", 2, 95),
    ("24002", "Ali Demir", "Bilgisayar", 1, 72),
    ("24003", "Zeynep Kaya", "Yazılım", 2, 76),
    ("24004", "Mehmet Çelik", "Elektrik", 3, 48),
    ("24005", "Deniz Aksoy", "Yazılım", 1, 59),
    ("24006", "Ece Arslan", "Bilgisayar", 2, 82),
    ("24007", "Mert Çelik", "Elektrik", 2, 60),
    ("24008", "Elif Yıldız", "Yazılım", 3, 88),
]
ALANLAR = ["ogr_no", "ad_soyad", "bolum", "sinif", "not"]


def verileri_ekle(koleksiyon=collection):
    """Aynı öğrenci numarasına ait kayıtları çoğaltmadan ekle/güncelle."""
    koleksiyon.create_index("ogr_no", unique=True)
    for satir in VERILER:
        belge = dict(zip(ALANLAR, satir))
        koleksiyon.update_one(
            {"ogr_no": belge["ogr_no"]},
            {"$set": belge},
            upsert=True,
        )
    return koleksiyon.count_documents({})


if __name__ == "__main__":
    try:
        baglantiyi_kontrol_et()
        toplam = verileri_ekle()
        print(f"Örnek veriler hazır. Koleksiyondaki toplam belge: {toplam}")
        print("Temiz bir koleksiyonda beklenen toplam: 8.")
    except PyMongoError as hata:
        print(f"MongoDB hatası: {hata}")
        raise SystemExit(1)
