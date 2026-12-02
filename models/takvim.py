# Fatma Nur Ahlatcık - 260411300
from database import baglanti_al


class HucreTakvimi:
    def kullanicinin_deneylerini_getir(self, kullanici_adi):
        # İK-08: Araştırmacılar arası veri paylaşımına izin verilmez.
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute(
            'SELECT "deney_adi", "renk" FROM "deneyler" WHERE "kullanici_adi" = ? AND "aktif_mi" = 1',
            (kullanici_adi,)
        )
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def deney_islemlerini_getir(self, deney_adi, kullanici_adi):
        baglanti = baglanti_al()
        imlec = baglanti.cursor()

        imlec.execute('SELECT "kullanici_adi" FROM "deneyler" WHERE "deney_adi" = ?', (deney_adi,))
        deney = imlec.fetchone()

        if deney is None:
            baglanti.close()
            return False, "Bu isimde bir deney bulunamadı.", []

        # İK-08: Araştırmacılar arası veri paylaşımına izin verilmez.
        if deney[0] != kullanici_adi:
            baglanti.close()
            return False, "Erişim reddedildi (İK-08): Başka bir araştırmacının hücre takvimini görüntüleyemezsiniz.", []

        imlec.execute(
            'SELECT "islem_tarihi", "islem_adı", "aciklama", "icon_rengi" FROM "hucreTakvimi" WHERE "deney_Adi" = ? ORDER BY "islem_tarihi" DESC',
            (deney_adi,)
        )
        islemler = imlec.fetchall()
        baglanti.close()
        return True, "Hücre takvimi işlemleri getirildi.", islemler

    def islem_ekle(self, deney_adi, kullanici_adi, islem_tarihi, islem_adi, aciklama, icon_rengi):
        baglanti = baglanti_al()
        imlec = baglanti.cursor()

        imlec.execute('SELECT "kullanici_adi" FROM "deneyler" WHERE "deney_adi" = ?', (deney_adi,))
        deney = imlec.fetchone()

        if deney is None:
            baglanti.close()
            return False, "Seçilen deney bulunamadı."

        # İK-08: Araştırmacılar arası veri paylaşımına izin verilmez.
        if deney[0] != kullanici_adi:
            baglanti.close()
            return False, "İşlem reddedildi (İK-08): Başka bir araştırmacının deneyine işlem ekleyemezsiniz."

        if islem_adi == "Seçilmedi" and aciklama.strip() == "":
            baglanti.close()
            return False, "Lütfen bir işlem türü seçin veya kısa bir açıklama yazın."

        # İK-14: Deneylere ait detaylı işlemler deneyin özel Hücre Takvimine kaydedilir.
        imlec.execute(
            'INSERT INTO "hucreTakvimi" ("deney_Adi", "islem_tarihi", "islem_adı", "aciklama", "icon_rengi") VALUES (?, ?, ?, ?, ?)',
            (deney_adi, str(islem_tarihi), islem_adi, aciklama.strip(), icon_rengi)
        )
        baglanti.commit()
        baglanti.close()
        return True, "İşlem özel Hücre Takvimine başarıyla kaydedildi (İK-14)."


class GenelTakvim:
    def ozet_kaydet(self, kullanici_adi, deney_adi, tarih, renk):
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute(
            'INSERT INTO "genelTakvim" ("kullanici_adi", "deney_adi", "tarih", "renk") VALUES (?, ?, ?, ?)',
            (kullanici_adi, deney_adi, str(tarih), renk)
        )
        baglanti.commit()
        baglanti.close()

    def aktif_deney_ozetlerini_getir(self, kullanici_adi):
        # İK-08: Yalnızca giriş yapan araştırmacının aktif deneyleri getirilir.
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute(
            'SELECT "deney_adi", "renk", "başlangic", "bitiş" FROM "deneyler" WHERE "kullanici_adi" = ? AND "aktif_mi" = 1',
            (kullanici_adi,)
        )
        ozetler = imlec.fetchall()
        baglanti.close()
        return ozetler

    def gunluk_olaylari_getir(self, kullanici_adi, secilen_tarih):
        # İK-08: Yalnızca giriş yapan araştırmacının seçili gündeki deneyleri getirilir.
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute(
            'SELECT "deney_adi", "renk" FROM "deneyler" WHERE "kullanici_adi" = ? AND "aktif_mi" = 1 AND "başlangic" <= ? AND "bitiş" >= ?',
            (kullanici_adi, str(secilen_tarih), str(secilen_tarih))
        )
        gunluk_liste = imlec.fetchall()
        baglanti.close()
        return gunluk_liste

    def detay_girisi_kontrol(self, detay_metni):
        # İK-14: Genel Takvimde deneylere ait detaylı bilgi girilmez.
        if detay_metni.strip() != "":
            return False, "İşlem reddedildi (İK-14): Genel Takvimde deneylere ait detaylı bilgi girilemez! Lütfen deneyin özel Hücre Takvimine gidin."
        return True, "Genel Takvimde yalnızca aktif deneylerin özet bilgileri gösterilir."