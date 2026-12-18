# Öğrenci Sorgulama Sistemi – Laboratuvar Başlangıç Projesi

**Öğrenci sürümü:** Arayüz, bağlantı ve örnek veriler hazır. TODO görevlerini tamamlayınız.

## Kurulum ve çalıştırma

1. Proje klasörünü ZIP'ten çıkarın, PyCharm'da **Open** ile açın.
2. Python 3.10+ ortamını seçin. MongoDB Community Server yüklü ve çalışır durumda olmalıdır.
   Varsayılan bağlantı `mongodb://localhost:27017` adresidir. Compass zorunlu değildir.
3. PyCharm Terminal'de proje kök klasöründe aşağıdaki komutları uygulayın:

```bash
python -m pip install -r requirements.txt
python database.py
python seed_data.py
python sorgu_deneme.py
python main.py
```

`database.py` bağlantıyı test eder. `seed_data.py`, `okul_lab` veritabanındaki
`ogrenciler` koleksiyonunu kodla oluşturur. Temiz bir koleksiyonda 8 belge vardır.
Aynı seed dosyası tekrar çalıştırılırsa aynı öğrenci numaralarına sahip belgeler
çoğalmaz. Mevcut farklı kayıtları silmez; bu yüzden önceden veri varsa toplam değişebilir.
Önceki derslerden bağımsız ve temiz bir MongoDB koleksiyonu kullanın.

Arayüzü düzenlemek için Qt Designer'da `ui/main.ui` dosyasını açın. Proje PyQt5
`uic.loadUi()` ile çalışır; UI dosyasını Python'a dönüştürmek gerekmez.

## Dosyalar
- `database.py`: MongoDB bağlantısı
- `seed_data.py`: 8 kurgusal öğrenci kaydı
- `sorgu_deneme.py`: 19 bağımsız MongoDB sorgu fonksiyonu
- `main.py`: PyQt5 uygulaması, sinyal-slot bağlantıları ve üç temel metot
- `ui/main.ui`: Düzenlenebilir Qt Designer arayüzü
- `requirements.txt`: Gerekli Python paketleri
- `.gitignore`: Git'e alınmaması gereken dosyalar

## Git/GitHub
Git kurulu olmalı. GitHub üzerinde boş bir depo oluşturun (README, lisans veya
.gitignore eklemeden). Terminalde proje klasöründe:

```bash
git init
git status
git add .
git status
git commit -m "Ilk uygulama surumu"
git branch -M main
git remote add origin REPO_URL
git remote -v
git push -u origin main
```

`REPO_URL` yerine GitHub'daki kendi deponuzun HTTPS adresini yazın.
Git kimliği ayarlanmamışsa kendi değerlerinizle `git config user.name "Ad Soyad"`
ve `git config user.email "mail@example.com"` komutlarını çalıştırın.
Sonraki değişikliklerde `git add .`, `git commit -m "Degisiklik aciklamasi"`,
`git push` komutlarını kullanın. Gerçek öğrenci verisi, parola, token veya
sanal ortam klasörü göndermeyin.

## Yapılacaklar

1. `sorgu_deneme.py` içindeki 19 fonksiyonun TODO'larını tamamlayın.
   Her fonksiyon kendisine verilen parametreleri kullanmalı; liste döndüren
   sorguların sonucu `list` olmalıdır. `find_one` bir belge veya None döndürür.
   `kayit_sayisi` bir tam sayı döndürür. Geçersiz aralık/sayfa değerlerini kontrol edin.
2. `main.py` içindeki `sorgula()`, `listele()` ve `temizle()` metotlarının
   18 TODO adımını tamamlayın. Geçici mesaj ve `pass` satırlarını kaldırın.
3. Arayüzün objectName değerlerini değiştirmeyin. Hazır sinyal-slot bağlantılarını kullanın.
4. Uygulamayı test edip en az iki anlamlı commit ile GitHub'a gönderin.
5. Ek görev: 50 kurgusal öğrenciye genişletin ve sayfalama veya çoklu bölüm filtresi ekleyin.

Başlangıçta `main.py` penceresi açılır; sorgulama ve sonuç tablosu boş kalır.
`sorgu_deneme.py` tamamlanmamış fonksiyonları TODO olarak bildirir.

## Beklenen uygulama testleri (temiz 8 kayıtla)

Her testten önce **Temizle** butonunu kullanın. 

| Test | Beklenen sonuç |
|---|---|
| Açılış / Tümünü listele | 8 / 8 |
| No: 24001 | Ayşe Yılmaz, 1 / 1 |
| Ad: Çelik | Mehmet ve Mert Çelik, 2 / 2 |
| Bölüm: Yazılım, sınıf: 2, not: 60–100 | Ayşe ve Zeynep, 2 / 2 |
| Not aralığı: 60–80 | Ali, Zeynep ve Mert, 3 / 3 |
| Sıralama: En yüksek 5 | 95, 88, 82, 76, 72; 5 / 8 |
| Min 90, maks 60 | Uyarı ve önceki tablonun korunması |
| No: 99999 | Boş tablo, 0 / 0 |

Konsol sorgularında örneğin $gte:60 sonucu 6, $gt:60 sonucu 5; $in ile Yazılım
ve Bilgisayar 6, $nin ile 2 belge; $and ile Yazılım ve 2. sınıf 2,
$or ile not >=90 veya 1. sınıf 3 belge döndürmelidir.
