# Sabriye İdil Uçarlar - 260411302

import streamlit as st
from database import baglanti_al


class YapilacaklarListesi:
    def __init__(self, kullanici_adi: str):
        self._kullaniciAdi: str = kullanici_adi

    def gorevleriGetir(self):
        conn = baglanti_al()
        cursor = conn.cursor()

        # IK-08: Araştırmacılar arası veri paylaşımına izin verilmez.
        cursor.execute(
            'SELECT rowid, "gorev", "tamamlandı_mı" FROM "yapılacaklarıListesi" WHERE "kullanici_adi" = ?',
            (self._kullaniciAdi,)
        )
        gorevler = cursor.fetchall()
        conn.close()
        return gorevler

    def gorevEkle(self, gorev: str):
        if not gorev or gorev.strip() == "":
            st.error("Görev metni boş bırakılamaz.")
            return False

        conn = baglanti_al()
        conn.execute(
            'INSERT INTO "yapılacaklarıListesi" ("kullanici_adi", "gorev", "tamamlandı_mı") VALUES (?, ?, 0)',
            (self._kullaniciAdi, gorev.strip())
        )
        conn.commit()
        conn.close()
        st.success("Görev eklendi.")
        return True

    def gorevDuzenle(self, gorev_id: int, yeni_gorev: str):
        if not yeni_gorev or yeni_gorev.strip() == "":
            st.error("Yeni görev metni boş bırakılamaz.")
            return False

        conn = baglanti_al()
        # IK-08: Araştırmacılar arası veri paylaşımına izin verilmez.
        conn.execute(
            'UPDATE "yapılacaklarıListesi" SET "gorev" = ? WHERE rowid = ? AND "kullanici_adi" = ?',
            (yeni_gorev.strip(), gorev_id, self._kullaniciAdi)
        )
        conn.commit()
        conn.close()
        st.success("Görev güncellendi.")
        return True

    def gorevTamamla(self, gorev_id: int):
        conn = baglanti_al()

        # IK-11: Yapılacaklar listesindeki görevler tamamlandı olarak işaretlendiğinde listeden otomatik olarak silinir.
        conn.execute(
            'DELETE FROM "yapılacaklarıListesi" WHERE rowid = ? AND "kullanici_adi" = ?',
            (gorev_id, self._kullaniciAdi)
        )
        conn.commit()
        conn.close()
        st.success("Görev tamamlandı ve listeden silindi.")
        return True

    def gorevSil(self, gorev_id: int):
        conn = baglanti_al()
        conn.execute(
            'DELETE FROM "yapılacaklarıListesi" WHERE rowid = ? AND "kullanici_adi" = ?',
            (gorev_id, self._kullaniciAdi)
        )
        conn.commit()
        conn.close()
        st.success("Görev silindi.")
        return True