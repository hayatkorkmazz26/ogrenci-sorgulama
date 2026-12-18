"""Öğrenci Sorgulama Sistemi – PyQt5, Qt Designer ve MongoDB."""
import sys
import re
from pathlib import Path
from PyQt5 import uic
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QTableWidgetItem, QMessageBox, QHeaderView
)
from pymongo.errors import PyMongoError
from database import collection


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        yol = Path(__file__).parent / "ui" / "main.ui"
        uic.loadUi(str(yol), self)

        self.tblOgrenciler.setColumnCount(5)
        self.tblOgrenciler.setHorizontalHeaderLabels(
            ["No", "Ad Soyad", "Bölüm", "Sınıf", "Not"]
        )
        self.tblOgrenciler.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        # Sinyal-slot bağlantıları hazır.
        self.btnSorgula.clicked.connect(self.sorgula)
        self.btnTum.clicked.connect(lambda: self.listele({}))
        self.btnTemizle.clicked.connect(self.temizle)

        # İlk açılışta bütün kayıtları göster.
        self.listele({})

    def sorgula(self):
        """Arayüz değerlerinden bir MongoDB filtre sözlüğü oluştur."""
        filtre = {}

        ogr_no = self.txtNo.text().strip()
        ad = self.txtAd.text().strip()

        if ogr_no:
            filtre["ogr_no"] = ogr_no

        if ad:
            filtre["ad_soyad"] = {"$regex": re.escape(ad), "$options": "i"}

        bolum = self.cmbBolum.currentText()
        if bolum != "Tümü":
            filtre["bolum"] = bolum

        sinif = self.cmbSinif.currentText()
        if sinif != "Tümü":
            filtre["sinif"] = int(sinif)

        min_not = self.spinMin.value()
        max_not = self.spinMax.value()

        if min_not > max_not:
            QMessageBox.warning(
                self,
                "Geçersiz Aralık",
                "Minimum not, maksimum nottan büyük olamaz."
            )
            return

        filtre["not"] = {"$gte": min_not, "$lte": max_not}

        sirala = self.cmbSirala.currentText()
        self.listele(filtre, sirala)

    def listele(self, filtre, sirala="Numara artan"):
        """Filtreye uygun kayıtları MongoDB'den al ve tabloda göster."""
        try:
            cursor = collection.find(filtre, {"_id": 0})

            if sirala == "Not artan":
                cursor = cursor.sort([("not", 1), ("ogr_no", 1)])
            elif sirala in ("Not azalan", "En yüksek 5"):
                cursor = cursor.sort([("not", -1), ("ogr_no", 1)])
            else:
                cursor = cursor.sort("ogr_no", 1)

            if sirala == "En yüksek 5":
                cursor = cursor.limit(5)

            kayitlar = list(cursor)
            toplam = collection.count_documents(filtre)

        except PyMongoError as hata:
            QMessageBox.critical(
                self,
                "Veritabanı Hatası",
                f"MongoDB sorgusu çalıştırılamadı:\n{hata}"
            )
            return

        self.tblOgrenciler.setRowCount(len(kayitlar))
        alanlar = ["ogr_no", "ad_soyad", "bolum", "sinif", "not"]

        for satir_idx, belge in enumerate(kayitlar):
            for sutun_idx, alan in enumerate(alanlar):
                deger = str(belge.get(alan, ""))
                self.tblOgrenciler.setItem(
                    satir_idx, sutun_idx, QTableWidgetItem(deger)
                )

        self.lblSayac.setText(f"Gösterilen: {len(kayitlar)} / {toplam}")

    def temizle(self):
        """Tüm filtreleri sıfırla."""
        self.txtNo.clear()
        self.txtAd.clear()
        self.cmbBolum.setCurrentIndex(0)
        self.cmbSinif.setCurrentIndex(0)
        self.cmbSirala.setCurrentIndex(0)
        self.spinMin.setValue(0)
        self.spinMax.setValue(100)
        self.listele({})


if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = MainWindow()
    pencere.show()
    sys.exit(app.exec_())