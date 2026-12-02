# Fatma Nur Ahlatcık - 260411300
from datetime import date
import streamlit as st
from models.deney import Deney
from models.yonetici import HucreHatti, Besiyeri, Kimyasal
from models.takvim import GenelTakvim


def yeni_deney_ekrani():
    st.title("Yeni Deney Oluştur")

    kullanici_adi = st.session_state.get("kullanici_adi", "admin")

    hucre_hatti = HucreHatti()
    besiyeri = Besiyeri()
    kimyasal = Kimyasal()
    genel_takvim = GenelTakvim()

    hat_isimleri = []
    for kayit in hucre_hatti.listele():
        hat_isimleri.append(kayit[0])

    besiyeri_isimleri = []
    for kayit in besiyeri.listele():
        besiyeri_isimleri.append(kayit[0])

    kimyasal_isimleri = []
    for kayit in kimyasal.listele():
        kimyasal_isimleri.append(kayit[0])

    deney_adi = st.text_input("Deney Adı")
    renk = st.selectbox("Deney Renk İkonu", ["Mavi", "Yeşil", "Mor", "Turuncu", "Kırmızı", "Sarı"])

    baslangic_tarihi = st.date_input("Planlanan Başlangıç Tarihi", value=date.today())
    bitis_tarihi = st.date_input("Tahmini Bitiş Tarihi", value=date.today())

    secilen_hat = st.selectbox("Hücre Hattı", hat_isimleri)
    secilen_besiyeri = st.selectbox("Besiyeri", besiyeri_isimleri)
    secilen_kimyasallar = st.multiselect("Solüsyon ve Kimyasallar", kimyasal_isimleri)

    if st.button("Deneyi Kaydet"):
        yeni_deney = Deney.deneyOluştur(
            deney_adi,
            str(baslangic_tarihi),
            str(bitis_tarihi),
            renk,
            kullanici_adi
        )

        if yeni_deney is not None:
            if secilen_hat is not None:
                yeni_deney.hücreHattıAta(secilen_hat)

            if secilen_besiyeri is not None:
                yeni_deney.besiyeri(secilen_besiyeri)

            if len(secilen_kimyasallar) > 0:
                yeni_deney.kimyasallar(", ".join(secilen_kimyasallar))

            genel_takvim.ozet_kaydet(kullanici_adi, deney_adi.strip(), str(baslangic_tarihi), renk)