# Sabriye İdil Uçarlar - 260411302

import streamlit as st
from database import baglanti_al


class Kullanici:
    kayıtlı_kullanıcılar = []

    def __init__(self, kullanıcıAdı="", şifre="", ad="", soyad="", rol="arastirmaci"):
        self._kullanıcıAdı = kullanıcıAdı
        self._şifre = şifre
        self._aktiflik = False
        self.kullanici_adi = kullanıcıAdı
        self.ad = ad
        self.soyad = soyad
        self.rol = rol

    def getKullanıcıAdı(self):
        return self._kullanıcıAdı

    @classmethod
    def kayıtOl(cls, ad, soyad, kullanıcıAdı, şifre):
        if ad.strip() == "" or soyad.strip() == "" or kullanıcıAdı.strip() == "":
            st.error("Ad, soyad ve kullanıcı adı boş bırakılamaz.")
            return None

        # IK-02: Şifre en az 8 karakterli olmalıdır.
        if len(şifre) < 8:
            st.error("Şifre en az 8 karakterli olmalıdır.")
            return None

        conn = baglanti_al()
        cursor = conn.cursor()

        # IK-01: Benzersiz bir kullanıcı adı olmalıdır.
        cursor.execute(
            'SELECT "kullanici_adi" FROM "kullanicilar" WHERE "kullanici_adi" = ?',
            (kullanıcıAdı.strip(),)
        )
        kayit = cursor.fetchone()
        if kayit != None:
            conn.close()
            st.error("Bu kullanıcı adı zaten alınmış, başka bir ad deneyin.")
            return None

        # IK-03: Yeni kayıt yönetici onayı bekler (onayli_mi = 0).
        cursor.execute(
            'INSERT INTO "kullanicilar" ("ad", "soyad", "kullanici_adi", "sifre", "rol", "onayli_mi") VALUES (?, ?, ?, ?, ?, 0)',
            (ad.strip(), soyad.strip(), kullanıcıAdı.strip(), şifre, "arastirmaci")
        )
        conn.commit()
        conn.close()

        yeni_kullanıcı = cls(kullanıcıAdı.strip(), şifre, ad.strip(), soyad.strip(), "arastirmaci")
        cls.kayıtlı_kullanıcılar.append(yeni_kullanıcı)
        st.success("Kayıt oluşturuldu. Yönetici onayından sonra giriş yapabilirsiniz.")
        return yeni_kullanıcı

    def girişYap(self, kullanıcıAdı, şifre):
        conn = baglanti_al()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT "ad", "soyad", "kullanici_adi", "sifre", "rol", "onayli_mi", "arsivlendi_mi" FROM "kullanicilar" WHERE "kullanici_adi" = ? AND "sifre" = ?',
            (kullanıcıAdı.strip(), şifre)
        )
        satir = cursor.fetchone()
        conn.close()

        if satir == None:
            st.error("Kullanıcı adı veya şifre yanlış.")
            return False

        ad, soyad, k_adi, kayitli_sifre, rol, onayli_mi, arsivlendi_mi = satir

        # IK-13: Arşivlenen hesaplar giriş yapamaz.
        if arsivlendi_mi == 1:
            st.error("Bu hesap arşivlenmiştir, giriş yapılamaz.")
            return False

        # IK-03: Yönetici onayı olmadan giriş yapılamaz.
        if onayli_mi == 0:
            st.error("Hesabınız henüz yönetici tarafından onaylanmadı.")
            return False

        self._kullanıcıAdı = k_adi
        self._şifre = kayitli_sifre
        self._aktiflik = True
        self.kullanici_adi = k_adi
        self.ad = ad
        self.soyad = soyad
        self.rol = rol
        st.success("Giriş başarılı.")
        return True

    def çıkışYap(self):
        self._aktiflik = False
        return True

    def profilGüncelle(self, yeniAd, yeniSoyad, yeniŞifre):
        if yeniAd.strip() == "" or yeniSoyad.strip() == "":
            st.error("Ad ve soyad boş bırakılamaz.")
            return False

        # IK-02: Şifre en az 8 karakterli olmalıdır.
        if len(yeniŞifre) < 8:
            st.error("Şifre en az 8 karakterli olmalıdır.")
            return False

        conn = baglanti_al()
        cursor = conn.cursor()
        cursor.execute(
            'UPDATE "kullanicilar" SET "ad" = ?, "soyad" = ?, "sifre" = ? WHERE "kullanici_adi" = ?',
            (yeniAd.strip(), yeniSoyad.strip(), yeniŞifre, self._kullanıcıAdı)
        )
        conn.commit()
        conn.close()

        self.ad = yeniAd.strip()
        self.soyad = yeniSoyad.strip()
        self._şifre = yeniŞifre
        st.success("Profil bilgileri güncellendi.")
        return True