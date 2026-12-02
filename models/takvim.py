# Fatma Nur Ahlatcık - 260411300

from database import baglanti_kur


class Yonetici:
    def onaysiz_kullanicilari_getir(self):
        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("SELECT id, ad, soyad, kullanici_adi FROM kullanicilar WHERE onayli = 0")
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def hesap_onayla(self, kullanici_id, rol):
        if rol != "yonetici":
            return False, "İşlem reddedildi: Bu işlemi yalnızca Yönetici yapabilir."

        # İK-03: Yeni kayıt olan bir hesap Yönetici tarafından onaylanmadan sisteme giriş yapamaz.
        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("UPDATE kullanicilar SET onayli = 1 WHERE id = ?", (kullanici_id,))
        baglanti.commit()
        baglanti.close()
        return True, "Kullanıcı hesabı onaylandı."


class HucreHatti:
    def listele(self):
        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("SELECT id, ad FROM hucre_hatlari WHERE arsivlendi = 0")
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def arsivdekileri_listele(self):
        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("SELECT id, ad FROM hucre_hatlari WHERE arsivlendi = 1")
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def ekle(self, ad, rol):
        # İK-12: Sisteme tanımlanmış hücre hatlarını, besiyerlerini, solüsyonları yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici hücre hattı ekleyebilir."

        if ad.strip() == "":
            return False, "Hücre hattı adı boş bırakılamaz."

        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("INSERT INTO hucre_hatlari (ad, arsivlendi) VALUES (?, 0)", (ad.strip(),))
        baglanti.commit()
        baglanti.close()
        return True, "Hücre hattı eklendi."

    def hat_adi_guncelle(self, hat_id, yeni_ad, rol):
        # İK-12: Sisteme tanımlanmış hücre hatlarını, besiyerlerini, solüsyonları yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici hücre hattı güncelleyebilir."

        if yeni_ad.strip() == "":
            return False, "Yeni ad boş bırakılamaz."

        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("UPDATE hucre_hatlari SET ad = ? WHERE id = ?", (yeni_ad.strip(), hat_id))
        baglanti.commit()
        baglanti.close()
        return True, "Hücre hattı adı güncellendi."

    def hat_sil(self, hat_id, rol):
        # İK-12: Sisteme tanımlanmış hücre hatlarını, besiyerlerini, solüsyonları yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici silme işlemi yapabilir."

        # İK-13: Yönetici tarafından silinen hiçbir veri kalıcı olarak silinmez.
        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("UPDATE hucre_hatlari SET arsivlendi = 1 WHERE id = ?", (hat_id,))
        baglanti.commit()
        baglanti.close()
        return True, "Hücre hattı kalıcı olarak silinmedi, arşive alındı (İK-13)."


class Besiyeri:
    def listele(self):
        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("SELECT id, ad FROM besiyerleri WHERE arsivlendi = 0")
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def arsivdekileri_listele(self):
        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("SELECT id, ad FROM besiyerleri WHERE arsivlendi = 1")
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def ekle(self, ad, rol):
        # İK-12: Sisteme tanımlanmış hücre hatlarını, besiyerlerini, solüsyonları yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici besiyeri ekleyebilir."

        if ad.strip() == "":
            return False, "Besiyeri adı boş bırakılamaz."

        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("INSERT INTO besiyerleri (ad, arsivlendi) VALUES (?, 0)", (ad.strip(),))
        baglanti.commit()
        baglanti.close()
        return True, "Besiyeri eklendi."

    def besiyeri_adi_guncelle(self, besiyeri_id, yeni_ad, rol):
        # İK-12: Sisteme tanımlanmış hücre hatlarını, besiyerlerini, solüsyonları yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici besiyeri güncelleyebilir."

        if yeni_ad.strip() == "":
            return False, "Yeni ad boş bırakılamaz."

        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("UPDATE besiyerleri SET ad = ? WHERE id = ?", (yeni_ad.strip(), besiyeri_id))
        baglanti.commit()
        baglanti.close()
        return True, "Besiyeri adı güncellendi."

    def besiyeri_sil(self, besiyeri_id, rol):
        # İK-12: Sisteme tanımlanmış hücre hatlarını, besiyerlerini, solüsyonları yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici silme işlemi yapabilir."

        # İK-13: Yönetici tarafından silinen hiçbir veri kalıcı olarak silinmez.
        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("UPDATE besiyerleri SET arsivlendi = 1 WHERE id = ?", (besiyeri_id,))
        baglanti.commit()
        baglanti.close()
        return True, "Besiyeri kalıcı olarak silinmedi, arşive alındı (İK-13)."


class Kimyasal:
    def listele(self):
        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("SELECT id, ad FROM kimyasallar WHERE arsivlendi = 0")
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def arsivdekileri_listele(self):
        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("SELECT id, ad FROM kimyasallar WHERE arsivlendi = 1")
        liste = imlec.fetchall()
        baglanti.close()
        return liste

    def ekle(self, ad, rol):
        # İK-12: Sisteme tanımlanmış hücre hatlarını, besiyerlerini, solüsyonları yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici kimyasal ekleyebilir."

        if ad.strip() == "":
            return False, "Kimyasal adı boş bırakılamaz."

        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("INSERT INTO kimyasallar (ad, arsivlendi) VALUES (?, 0)", (ad.strip(),))
        baglanti.commit()
        baglanti.close()
        return True, "Kimyasal eklendi."

    def kimyasal_adi_guncelle(self, kimyasal_id, yeni_ad, rol):
        # İK-12: Sisteme tanımlanmış hücre hatlarını, besiyerlerini, solüsyonları yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici kimyasal güncelleyebilir."

        if yeni_ad.strip() == "":
            return False, "Yeni ad boş bırakılamaz."

        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("UPDATE kimyasallar SET ad = ? WHERE id = ?", (yeni_ad.strip(), kimyasal_id))
        baglanti.commit()
        baglanti.close()
        return True, "Kimyasal adı güncellendi."

    def kimyasal_sil(self, kimyasal_id, rol):
        # İK-12: Sisteme tanımlanmış hücre hatlarını, besiyerlerini, solüsyonları yalnızca Yönetici güncelleyebilir.
        if rol != "yonetici":
            return False, "İşlem reddedildi (İK-12): Yalnızca Yönetici silme işlemi yapabilir."

        # İK-13: Yönetici tarafından silinen hiçbir veri kalıcı olarak silinmez.
        baglanti = baglanti_kur()
        imlec = baglanti.cursor()
        imlec.execute("UPDATE kimyasallar SET arsivlendi = 1 WHERE id = ?", (kimyasal_id,))
        baglanti.commit()
        baglanti.close()
        return True, "Kimyasal kalıcı olarak silinmedi, arşive alındı (İK-13)."