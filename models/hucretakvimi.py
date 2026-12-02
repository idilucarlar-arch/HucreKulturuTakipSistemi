# Sabriye İdil Uçarlar 26041102


class HücreTakvimi:

    def __init__(self, ay: int, yil: int, iconRengi: str = "Mavi"):
        self._işlemTarihi: str = ""
        self._işlemAdı: str = ""
        self._görüntülenenAy: int = ay
        self._görüntülenenYıl: int = yil
        self._işlemIconRengi: str = iconRengi
        self._açıklama: str = ""
        self._islemler: list = []

    def işlemEkle(self, tarih: str, açıklama: str, işlemAdı: str):
        if not açıklama or not açıklama.strip():
            print("Hücre takvimine işlem eklenemedi.")
            return False

        self._işlemTarihi = tarih
        self._işlemAdı = işlemAdı
        self._açıklama = açıklama
        self._islemler.append({
            "tarih": tarih,
            "açıklama": açıklama,
            "işlemAdı": işlemAdı,
            "iconRengi": self._işlemIconRengi,
        })
        print("İşlem hücre takvimine eklendi.")
        return True
       # IK-14: Detaylı deney bilgileri (pasaj, besiyeri değişimi vb.) yalnızca özel Hücre Takvimine girilir.


    def işlemSil(self, tarih: str, işlemAdı: str):
        silindi = False
        kalanİşlemler = []
        for islem in self._islemler:
            if islem["tarih"] == tarih and islem["işlemAdı"] == işlemAdı:
                silindi = True
            else:
                kalanİşlemler.append(islem)
        self._islemler = kalanİşlemler
        return silindi

    def tariheGit(self, ay: int, yıl: int):
        self._görüntülenenAy = ay
        self._görüntülenenYıl = yıl

    def getGünlükİşlemler(self, tarih: str):
        gunluk = []
        for islem in self._islemler:
            if islem["tarih"] == tarih:
                gunluk.append(islem)
        return gunluk

    def getGüneAitIkonlar(self, tarih: str):
        ikonlar = []
        for islem in self._islemler:
            if islem["tarih"] == tarih:
                ikonlar.append(islem["iconRengi"])
        return ikonlar