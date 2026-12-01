# Sabriye İdil Uçarlar - 260411302

import streamlit as st
from database import baglanti_al


class DeneyNotları:
    def __init__(self, deney_adi: str, notİçeriği: str = ""):
        self._deneyAdı: str = deney_adi
        self._notİçeriği: str = ""
        self._maksKarakter: int = 5000

        conn = baglanti_al()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT "not_icerigi" FROM "deneyNotlari" WHERE "deney_adi" = ?',
            (self._deneyAdı,)
        )
        satir = cursor.fetchone()
        conn.close()

        if satir and satir[0] is not None:
            self._notİçeriği = satir[0]

        if notİçeriği != "":
            self.notGüncelle(notİçeriği)

    def maksKarakter(self, metin: str):

        # IK-07: Deney Notları sekmesine bir deney özelinde yalnızca 5000 karakter kullanılabilir.
        if len(metin) <= self._maksKarakter:
            return True
        else:
            st.error("5000 karakterden fazla kullanıldı, not kaydedilemez.")
            return False

    def notGüncelle(self, metin: str):

        # IK-06: Deney Notları sekmesine yalnızca metinsel notlar girilebilir.
        if not isinstance(metin, str):
            st.error("Deney notları kısmına sadece metin girilebilir.")
            return False

        if not self.maksKarakter(metin):
            return False

        self._notİçeriği = metin

        conn = baglanti_al()
        conn.execute(
            'INSERT OR REPLACE INTO "deneyNotlari" ("deney_adi", "not_icerigi") VALUES (?, ?)',
            (self._deneyAdı, metin)
        )
        conn.commit()
        conn.close()
        st.success("Deney notu kaydedildi.")
        return True

    def getNotIcerigi(self):
        return self._notİçeriği

    def getNotDetay(self):
        return self