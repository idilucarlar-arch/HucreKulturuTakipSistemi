# Fatma Nur Ahlatcık - 260411300
from datetime import date
import streamlit as st
from models.deney import Deney
from models.yonetici import HucreHatti, Besiyeri, Kimyasal


def yeni_deney_ekrani():
    st.title("Yeni Deney Oluştur")

    # Giriş yapan kullanıcının numarasını alır
    kullanici_id = st.session_state.get("kullanici_id", 2)

    # Seçenekleri getirmek ve kaydı yapmak için sınıfları çağırır
    hucre_hatti = HucreHatti()
    besiyeri = Besiyeri()
    kimyasal = Kimyasal()
    deney = Deney()

    # Hücre hatlarının sadece isimlerini listeye alır
    hat_isimleri = []
    for kayit in hucre_hatti.listele():
        hat_isimleri.append(kayit[1])

    # Besiyerlerinin sadece isimlerini listeye alır
    besiyeri_isimleri = []
    for kayit in besiyeri.listele():
        besiyeri_isimleri.append(kayit[1])

    # Kimyasalların sadece isimlerini listeye alır
    kimyasal_isimleri = []
    for kayit in kimyasal.listele():
        kimyasal_isimleri.append(kayit[1])

    # Ekrandaki form kutuları
    deney_adi = st.text_input("Deney Adı")
    renk = st.selectbox("Deney Renk İkonu", ["Mavi", "Yeşil", "Mor", "Turuncu", "Kırmızı", "Sarı"])

    baslangic_tarihi = st.date_input("Planlanan Başlangıç Tarihi", value=date.today())
    bitis_tarihi = st.date_input("Tahmini Bitiş Tarihi", value=date.today())

    secilen_hat = st.selectbox("Hücre Hattı", hat_isimleri)
    secilen_besiyeri = st.selectbox("Besiyeri", besiyeri_isimleri)
    secilen_kimyasallar = st.multiselect("Solüsyon ve Kimyasallar", kimyasal_isimleri)

    if st.button("Deneyi Kaydet"):
        # Seçilen birden fazla kimyasalı virgülle birleştirip tek metin yapar
        kimyasal_metni = ", ".join(secilen_kimyasallar)

        basarili, mesaj = deney.deney_olustur(
            kullanici_id,
            deney_adi,
            renk,
            str(baslangic_tarihi),
            str(bitis_tarihi),
            secilen_hat,
            secilen_besiyeri,
            kimyasal_metni
        )

        if basarili:
            st.success(mesaj)
        else:
            st.error(mesaj)