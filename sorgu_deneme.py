"""MongoDB FIND operatörleri – bağımsız konsol alıştırmaları."""
import re
from database import collection, baglantiyi_kontrol_et


def tumunu_getir():
    """find() ile bütün belgeleri liste olarak döndür."""
    return list(collection.find({}))


def numaraya_gore_bul(ogr_no):
    """find_one() ile numarası eşleşen belgeyi döndür; yoksa None."""
    return collection.find_one({"ogr_no": ogr_no})


def bolume_gore_bul(bolum):
    """Eşitlik ($eq veya doğrudan değer) ile seçilen bölümü listele."""
    return list(collection.find({"bolum": {"$eq": bolum}}))


def bolum_disinda_bul(bolum):
    """$ne ile seçilen bölüm dışında kalanları listele."""
    return list(collection.find({"bolum": {"$ne": bolum}}))


def notu_buyuk(sinir):
    """$gt ile sınırdan kesinlikle büyük notları getir."""
    return list(collection.find({"not": {"$gt": sinir}}))


def minimum_not(sinir):
    """$gte ile sınır ve üzerindeki notları getir."""
    return list(collection.find({"not": {"$gte": sinir}}))


def notu_kucuk(sinir):
    """$lt ile sınırdan kesinlikle küçük notları getir."""
    return list(collection.find({"not": {"$lt": sinir}}))


def maksimum_not(sinir):
    """$lte ile sınır ve altındaki notları getir."""
    return list(collection.find({"not": {"$lte": sinir}}))


def not_araligi(alt, ust):
    """Her iki sınır dahil not aralığındaki öğrencileri getir."""
    if alt > ust:
        raise ValueError("Alt sınır üst sınırdan büyük olamaz.")
    return list(collection.find({"not": {"$gte": alt, "$lte": ust}}))


def bolumler_icinde(bolumler):
    """$in ile verilen bölüm listesindeki değerlerden birini seç."""
    return list(collection.find({"bolum": {"$in": list(bolumler)}}))


def bolumler_disinda(bolumler):
    """$nin ile verilen bölümlerin dışındaki öğrencileri seç."""
    return list(collection.find({"bolum": {"$nin": list(bolumler)}}))


def bolum_ve_sinif(bolum, sinif):
    """$and ile iki koşulu da sağlayan öğrencileri getir."""
    return list(
        collection.find({"$and": [{"bolum": bolum}, {"sinif": sinif}]})
    )


def not_veya_sinif(not_siniri, sinif):
    """$or ile notu sınır ve üzeri VEYA sınıfı eşleşen öğrencileri getir."""
    return list(
        collection.find(
            {"$or": [{"not": {"$gte": not_siniri}}, {"sinif": sinif}]}
        )
    )


def ad_ara(aranan):
    """$regex ve $options ile harf duyarsız kısmi arama yap; re.escape kullan."""
    desen = re.escape(aranan)
    return list(
        collection.find({"ad_soyad": {"$regex": desen, "$options": "i"}})
    )


def nota_gore_sirala(yon=-1):
    """sort() ile notları sırala; yön 1 veya -1."""
    if yon not in (1, -1):
        raise ValueError("Sıralama yönü 1 veya -1 olmalıdır.")
    return list(collection.find({}).sort("not", yon))


def en_yuksek_n(n=5):
    """Azalan not sırası ve limit() ile en yüksek n öğrenci."""
    if n < 0:
        raise ValueError("n negatif olamaz.")
    if n == 0:
        return []
    return list(collection.find({}).sort("not", -1).limit(n))


def sayfala(sayfa=1, boyut=3):
    """Azalan not sırasını koruyarak skip() ve limit() ile sayfa getir."""
    if sayfa < 1 or boyut < 1:
        raise ValueError("Sayfa ve boyut değerleri en az 1 olmalıdır.")
    atla = (sayfa - 1) * boyut
    return list(collection.find({}).sort("not", -1).skip(atla).limit(boyut))


def ad_ve_not(sinir=80):
    """Notu eşik ve üzerinde olanların sadece ad_soyad ve not alanını getir; _id alanını dışarıda bırak."""
    return list(
        collection.find(
            {"not": {"$gte": sinir}},
            {"_id": 0, "ad_soyad": 1, "not": 1},
        )
    )


def kayit_sayisi(filtre=None):
    """count_documents() ile filtreye uyan belge sayısını döndür; filtre yoksa tüm kayıtlar."""
    return collection.count_documents(filtre or {})


if __name__ == "__main__":
    baglantiyi_kontrol_et()
    denemeler = [
        ("Tüm öğrenciler", tumunu_getir, ()),
        ("Numara 24001", numaraya_gore_bul, ("24001",)),
        ("Yazılım", bolume_gore_bul, ("Yazılım",)),
        ("Yazılım dışı", bolum_disinda_bul, ("Yazılım",)),
        ("Not > 60", notu_buyuk, (60,)),
        ("Not >= 60", minimum_not, (60,)),
        ("Not < 60", notu_kucuk, (60,)),
        ("Not <= 60", maksimum_not, (60,)),
        ("Not 60–80", not_araligi, (60, 80)),
        ("Yazılım veya Bilgisayar", bolumler_icinde, (["Yazılım", "Bilgisayar"],)),
        ("Yazılım ve Bilgisayar dışında", bolumler_disinda, (["Yazılım", "Bilgisayar"],)),
        ("Yazılım ve 2. sınıf", bolum_ve_sinif, ("Yazılım", 2)),
        ("Not >= 90 veya 1. sınıf", not_veya_sinif, (90, 1)),
        ("Adında Çelik geçen", ad_ara, ("çelik",)),
        ("Azalan not sırası", nota_gore_sirala, (-1,)),
        ("İlk 5", en_yuksek_n, (5,)),
        ("2. sayfa (3 kayıt)", sayfala, (2, 3)),
        ("Projection: ad ve not", ad_ve_not, (80,)),
        ("Not >= 60 sayısı", kayit_sayisi, ({"not": {"$gte": 60}},)),
    ]
    for baslik, fonksiyon, parametreler in denemeler:
        print("\n--- " + baslik + " ---")
        sonuc = fonksiyon(*parametreler)
        if isinstance(sonuc, list):
            for belge in sonuc:
                print(belge)
            print("Kayıt sayısı:", len(sonuc))
        else:
            print(sonuc)