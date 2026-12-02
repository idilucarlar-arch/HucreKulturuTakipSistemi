# Fatma Nur Ahlatcık - 260411300
from database import baglanti_al


class Yonetici:
    def onaysiz_kullanicilari_getir(self):
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute(
            'SELECT "kullanici_adi", "ad", "soyad" FROM "kullanicilar" WHERE "onayli_mi" = 0 AND "arsivlendi_mi" = 0'
        )
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def hesap_onayla(self, kullanici_adi, rol):
        # İK-03: Yeni kayıt olan bir hesap Yönetici tarafından onaylanmadan sisteme giriş yapamaz.
        if rol != "yonetici":
            return False, "İşlem reddedildi: Hesap onaylama işlemini yalnızca Yönetici yapabilir."

        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute(
            'UPDATE "kullanicilar" SET "onayli_mi" = 1 WHERE "kullanici_adi" = ?',
            (kullanici_adi,)
        )
        baglanti.commit()
        baglanti.close()
        return True, f"'{kullanici_adi}' kullanıcısının hesabı onaylandı (İK-03)."


class HucreHatti:
    def listele(self):
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('SELECT "hücreHattı_adi" FROM "hücre_hattı" WHERE "arsivlendi_mi" = 0')
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def arsivdekileri_listele(self):
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('SELECT "hücreHattı_adi" FROM "hücre_hattı" WHERE "arsivlendi_mi" = 1')
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def ekle(self, ad, rol):
        # İK-12: Sisteme tanımlanmış hücre hatlarını, besiyerlerini, solüsyonları yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici hücre hattı ekleyebilir."

        ad = ad.strip()
        if ad == "":
            return False, "Hücre hattı adı boş bırakılamaz."

        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('SELECT "hücreHattı_adi" FROM "hücre_hattı" WHERE "hücreHattı_adi" = ?', (ad,))
        if imlec.fetchone() is not None:
            baglanti.close()
            return False, "Bu hücre hattı zaten kayıtlı."

        imlec.execute('INSERT INTO "hücre_hattı" ("hücreHattı_adi", "arsivlendi_mi") VALUES (?, 0)', (ad,))
        baglanti.commit()
        baglanti.close()
        return True, f"'{ad}' hücre hattı eklendi."

    def hat_adi_guncelle(self, eski_ad, yeni_ad, rol):
        # İK-12: Yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici hücre hattı güncelleyebilir."

        yeni_ad = yeni_ad.strip()
        if yeni_ad == "":
            return False, "Yeni hücre hattı adı boş bırakılamaz."

        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('SELECT "hücreHattı_adi" FROM "hücre_hattı" WHERE "hücreHattı_adi" = ?', (yeni_ad,))
        if imlec.fetchone() is not None:
            baglanti.close()
            return False, "Bu isimde bir hücre hattı zaten var."

        imlec.execute(
            'UPDATE "hücre_hattı" SET "hücreHattı_adi" = ? WHERE "hücreHattı_adi" = ?',
            (yeni_ad, eski_ad)
        )
        baglanti.commit()
        baglanti.close()
        return True, f"'{eski_ad}' hücre hattı '{yeni_ad}' olarak güncellendi."

    def hat_sil(self, ad, rol):
        # İK-12: Yalnızca Yönetici silme (arşivleme) yapabilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici silme işlemi yapabilir."

        # İK-13: Yönetici tarafından silinen hiçbir veri kalıcı olarak silinmez.
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('UPDATE "hücre_hattı" SET "arsivlendi_mi" = 1 WHERE "hücreHattı_adi" = ?', (ad,))
        baglanti.commit()
        baglanti.close()
        return True, f"'{ad}' kalıcı olarak silinmedi, arşive alındı (İK-13)."


class Besiyeri:
    def listele(self):
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('SELECT "besiyeri_adi" FROM "besiyeri" WHERE "arsivlendi_mi" = 0')
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def arsivdekileri_listele(self):
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('SELECT "besiyeri_adi" FROM "besiyeri" WHERE "arsivlendi_mi" = 1')
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def ekle(self, ad, rol):
        # İK-12: Yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici besiyeri ekleyebilir."

        ad = ad.strip()
        if ad == "":
            return False, "Besiyeri adı boş bırakılamaz."

        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('SELECT "besiyeri_adi" FROM "besiyeri" WHERE "besiyeri_adi" = ?', (ad,))
        if imlec.fetchone() is not None:
            baglanti.close()
            return False, "Bu besiyeri zaten kayıtlı."

        imlec.execute('INSERT INTO "besiyeri" ("besiyeri_adi", "arsivlendi_mi") VALUES (?, 0)', (ad,))
        baglanti.commit()
        baglanti.close()
        return True, f"'{ad}' besiyeri eklendi."

    def besiyeri_adi_guncelle(self, eski_ad, yeni_ad, rol):
        # İK-12: Yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici besiyeri güncelleyebilir."

        yeni_ad = yeni_ad.strip()
        if yeni_ad == "":
            return False, "Yeni besiyeri adı boş bırakılamaz."

        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('SELECT "besiyeri_adi" FROM "besiyeri" WHERE "besiyeri_adi" = ?', (yeni_ad,))
        if imlec.fetchone() is not None:
            baglanti.close()
            return False, "Bu isimde bir besiyeri zaten var."

        imlec.execute(
            'UPDATE "besiyeri" SET "besiyeri_adi" = ? WHERE "besiyeri_adi" = ?',
            (yeni_ad, eski_ad)
        )
        baglanti.commit()
        baglanti.close()
        return True, f"'{eski_ad}' besiyeri '{yeni_ad}' olarak güncellendi."

    def besiyeri_sil(self, ad, rol):
        # İK-12: Yalnızca Yönetici silme (arşivleme) yapabilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici silme işlemi yapabilir."

        # İK-13: Yönetici tarafından silinen hiçbir veri kalıcı olarak silinmez.
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('UPDATE "besiyeri" SET "arsivlendi_mi" = 1 WHERE "besiyeri_adi" = ?', (ad,))
        baglanti.commit()
        baglanti.close()
        return True, f"'{ad}' kalıcı olarak silinmedi, arşive alındı (İK-13)."


class Kimyasal:
    def listele(self):
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('SELECT "kimyasal_adi" FROM "kimyasallar" WHERE "arsivlendi_mi" = 0')
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def arsivdekileri_listele(self):
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('SELECT "kimyasal_adi" FROM "kimyasallar" WHERE "arsivlendi_mi" = 1')
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def ekle(self, ad, rol):
        # İK-12: Yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici kimyasal ekleyebilir."

        ad = ad.strip()
        if ad == "":
            return False, "Kimyasal adı boş bırakılamaz."

        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('SELECT "kimyasal_adi" FROM "kimyasallar" WHERE "kimyasal_adi" = ?', (ad,))
        if imlec.fetchone() is not None:
            baglanti.close()
            return False, "Bu kimyasal zaten kayıtlı."

        imlec.execute('INSERT INTO "kimyasallar" ("kimyasal_adi", "arsivlendi_mi") VALUES (?, 0)', (ad,))
        baglanti.commit()
        baglanti.close()
        return True, f"'{ad}' kimyasalı eklendi."

    def kimyasal_adi_guncelle(self, eski_ad, yeni_ad, rol):
        # İK-12: Yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici kimyasal güncelleyebilir."

        yeni_ad = yeni_ad.strip()
        if yeni_ad == "":
            return False, "Yeni kimyasal adı boş bırakılamaz."

        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('SELECT "kimyasal_adi" FROM "kimyasallar" WHERE "kimyasal_adi" = ?', (yeni_ad,))
        if imlec.fetchone() is not None:
            baglanti.close()
            return False, "Bu isimde bir kimyasal zaten var."

        imlec.execute(
            'UPDATE "kimyasallar" SET "kimyasal_adi" = ? WHERE "kimyasal_adi" = ?',
            (yeni_ad, eski_ad)
        )
        baglanti.commit()
        baglanti.close()
        return True, f"'{eski_ad}' kimyasalı '{yeni_ad}' olarak güncellendi."

    def kimyasal_sil(self, ad, rol):
        # İK-12: Yalnızca Yönetici silme (arşivleme) yapabilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici silme işlemi yapabilir."

        # İK-13: Yönetici tarafından silinen hiçbir veri kalıcı olarak silinmez.
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute('UPDATE "kimyasallar" SET "arsivlendi_mi" = 1 WHERE "kimyasal_adi" = ?', (ad,))
        baglanti.commit()
        baglanti.close()
        return True, f"'{ad}' kalıcı olarak silinmedi, arşive alındı (İK-13)."