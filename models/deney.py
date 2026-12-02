# Sabriye İdil Uçarlar - 260411302

import streamlit as st
from database import baglanti_al


class Deney:
    aktif_deneyler: list = []
    geçmişDeneyler: list = []

    def __init__(self, ad: str, baslangıç: str, bitiş: str, renk: str):
        self._deneyAdı: str = ad
        self._seçilenRenk: str = renk
        self._baslangıçTarihi: str = baslangıç
        self._bitişTarihi: str = bitiş
        self._seçilenHücreHattı = None
        self._seçilenBesiyeri = None
        self._seçilenKimyasallar: list = []
        self._deneytakvimi: list = []
        self._notlar: list = []
        self._başariliMi = None
        self._sonlandiMi = False

    @classmethod
    def deneyOluştur(cls, deneyAdı: str, başlangıç: str, bitiş: str, renk: str, kullanıcıAdı: str):

        # IK-09: Araştırmacı yeni deney oluştururken deneyine isim vermek zorundadır.
        if not deneyAdı or deneyAdı.strip() == "":
            st.error("Deney oluşturulamadı. Deney adı boş bırakılamaz.")
            return None

        # IK-04: Başlangıç tarihi bitiş tarihinden önce olmalıdır.
        if str(başlangıç) >= str(bitiş):
            st.error("Başlangıç tarihi bitiş tarihinden önce olmalıdır.")
            return None

        conn = baglanti_al()
        cursor = conn.cursor()

        cursor.execute('SELECT "deney_adi" FROM "deneyler" WHERE "deney_adi" = ?', (deneyAdı.strip(),))
        if cursor.fetchone() is not None:
            conn.close()
            st.error("Bu isimde bir deney zaten kayıtlı, başka bir isim seçin.")
            return None

        # IK-15: Aktif deneylerin renk ikonları birbirinden farklı olmak zorundadır.
        cursor.execute(
            'SELECT "renk" FROM "deneyler" WHERE "kullanici_adi" = ? AND "aktif_mi" = 1',
            (kullanıcıAdı,)
        )
        aktif_renkler = [satir[0] for satir in cursor.fetchall()]
        if renk in aktif_renkler:
            conn.close()
            st.error("Farklı bir renk seçin. Bu renk başka bir aktif deneyde kullanılıyor.")
            return None

        # IK-10: Araştırmacının aynı anda birden fazla aktif deneyi olabilir.
        cursor.execute(
            """
            INSERT INTO "deneyler" ("deney_adi", "kullanici_adi", "renk", "başlangic", "bitiş", "aktif_mi")
            VALUES (?, ?, ?, ?, ?, 1)
            """,
            (deneyAdı.strip(), kullanıcıAdı, renk, str(başlangıç), str(bitiş))
        )
        cursor.execute(
            'INSERT OR IGNORE INTO "deneyNotlari" ("deney_adi", "not_icerigi") VALUES (?, \'\')',
            (deneyAdı.strip(),)
        )
        conn.commit()
        conn.close()

        yeni_deney = cls(deneyAdı.strip(), str(başlangıç), str(bitiş), renk)
        cls.aktif_deneyler.append(yeni_deney)
        st.success("Deney oluşturuldu.")
        return yeni_deney

    def hücreHattıAta(self, hücre):
        self._seçilenHücreHattı = hücre
        conn = baglanti_al()
        conn.execute(
            'UPDATE "deneyler" SET "hucre_hatti" = ? WHERE "deney_adi" = ?',
            (hücre, self._deneyAdı)
        )
        conn.commit()
        conn.close()
        st.success("Kullanılan hücre hattı seçildi.")

    def besiyeri(self, besiyeri):
        self._seçilenBesiyeri = besiyeri
        conn = baglanti_al()
        conn.execute(
            'UPDATE "deneyler" SET "besiyeri" = ? WHERE "deney_adi" = ?',
            (besiyeri, self._deneyAdı),
        )
        conn.commit()
        conn.close()
        st.success("Kullanılan besiyeri seçildi.")

    def kimyasallar(self, kimyasallar):
        self._seçilenKimyasallar.append(kimyasallar)
        kimyasal_metni = ", ".join(self._seçilenKimyasallar)
        conn = baglanti_al()
        conn.execute(
            'UPDATE "deneyler" SET "kimyasallar" = ? WHERE "deney_adi" = ?',
            (kimyasal_metni, self._deneyAdı)
        )
        conn.commit()
        conn.close()
        st.success("Kullanılan kimyasallar seçildi.")

    def deneySonlandır(self, bitişTarihi: str, başariliMi):
        # IK-16: Başarılı/Başarısız seçeneği işaretlenmediği sürece Geçmiş Deneylerim kısmında görüntülenemez.
        if başariliMi is None or başariliMi == "":
            st.error("Başarılı veya Başarısız seçimi yapılmadı. Deney sonlandırılamadı.")
            return False

        self._bitişTarihi = str(bitişTarihi)
        self._başariliMi = başariliMi
        self._sonlandiMi = True

        conn = baglanti_al()
        conn.execute(
            'UPDATE "deneyler" SET "bitiş" = ?, "aktif_mi" = 0, "basarili_mi" = ? WHERE "deney_adi" = ?',
            (self._bitişTarihi, başariliMi, self._deneyAdı)
        )
        conn.commit()
        conn.close()

        if self in Deney.aktif_deneyler:
            Deney.aktif_deneyler.remove(self)
        Deney.geçmişDeneyler.append(self)
        st.success("Deney sonlandırıldı.")
        return True

    def hücreTakvimineGit(self):
        return self._deneytakvimi

    def deneyNotlarınaGit(self):
        return self._notlar

    def getDeneyBilgileri(self):
        return self

    @classmethod
    def aktifDeneyleriGetir(cls, kullanıcıAdı: str):
        conn = baglanti_al()
        cursor = conn.cursor()

        # IK-08: Araştırmacılar arası veri paylaşımına izin verilmez.
        cursor.execute(
            """
            SELECT "deney_adi", "renk", "başlangic", "bitiş", "hucre_hatti", "besiyeri", "kimyasallar"
            FROM "deneyler"
            WHERE "kullanici_adi" = ? AND "aktif_mi" = 1
            """,
            (kullanıcıAdı,)
        )
        sonuclar = cursor.fetchall()
        conn.close()
        return sonuclar

    @classmethod
    def geçmişDeneyleriGetir(cls, kullanıcıAdı: str):
        conn = baglanti_al()
        cursor = conn.cursor()

        # IK-16: Başarılı/Başarısız işaretlenmeyen deneyler Geçmiş Deneylerim kısmında görünmez.
        cursor.execute(
            """
            SELECT "deney_adi", "renk", "başlangic", "bitiş", "basarili_mi"
            FROM "deneyler"
            WHERE "kullanici_adi" = ? AND "aktif_mi" = 0 AND "basarili_mi" IN ('Başarılı', 'Başarısız')
            """,
            (kullanıcıAdı,)
        )
        sonuclar = cursor.fetchall()
        conn.close()
        return sonuclar

    @classmethod
    def deneyAra(cls, kullanıcıAdı: str, arananAd: str):
        if not arananAd or arananAd.strip() == "":
            st.error("Lütfen aranacak deney adını girin.")
            return []

        conn = baglanti_al()
        cursor = conn.cursor()

        # IK-05: Arama butonunda yalnızca deney isimleri aranabilir.
        cursor.execute(
            """
            SELECT "deney_adi", "renk", "başlangic", "bitiş", "aktif_mi", "basarili_mi"
            FROM "deneyler"
            WHERE "kullanici_adi" = ? AND "deney_adi" LIKE ?
            """,
            (kullanıcıAdı, "%" + arananAd.strip() + "%")
        )
        sonuclar = cursor.fetchall()
        conn.close()

        if len(sonuclar) == 0:
            st.error("Arama yalnızca deney isimlerine göre yapılır. Eşleşen deney bulunamadı.")
        return sonuclar
    @classmethod
    def deneyGetir(cls, deneyAdı: str, kullanıcıAdı: str):
        conn = baglanti_al()
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT "deney_adi", "renk", "başlangic", "bitiş", "hucre_hatti", "besiyeri", "kimyasallar", "aktif_mi", "basarili_mi"
            FROM "deneyler"
            WHERE "deney_adi" = ? AND "kullanici_adi" = ?
            """,
            (deneyAdı, kullanıcıAdı)
        )
        satir = cursor.fetchone()
        conn.close()
        return satir

    @classmethod
    def malzemeleriGetir(cls):
        conn = baglanti_al()
        cursor = conn.cursor()

        cursor.execute('SELECT "hücreHattı_adi" FROM "hücre_hattı" WHERE "arsivlendi_mi" = 0')
        hucreler = [s[0] for s in cursor.fetchall()]

        cursor.execute('SELECT "besiyeri_adi" FROM "besiyeri" WHERE "arsivlendi_mi" = 0')
        besiyerleri = [s[0] for s in cursor.fetchall()]

        cursor.execute('SELECT "kimyasal_adi" FROM "kimyasallar" WHERE "arsivlendi_mi" = 0')
        kimyasallar = [s[0] for s in cursor.fetchall()]

        conn.close()
        return hucreler, besiyerleri, kimyasallar