# Sabriye İdil Uçarlar - 260411302

import streamlit as st
from models.deney import Deney
from models.deneyNotlari import DeneyNotları


def deney_detay_ekrani(aktif_kullanici):
    st.title("Deney Detayı")

    if "secili_deney_adi" not in st.session_state or st.session_state["secili_deney_adi"] == "":
        st.write("Henüz bir deney seçmediniz. Lütfen Deneylerim sayfasından bir deney seçin.")
        return

    secili_ad = st.session_state["secili_deney_adi"]
    satir = Deney.deneyGetir(secili_ad, aktif_kullanici.kullanici_adi)

    if satir is None:
        st.error("Deney bulunamadı.")
        return

    ad, renk, baslangic, bitis, hucre_hatti, besiyeri, kimyasallar, aktif_mi, basarili_mi = satir

    deney = Deney(ad, baslangic, bitis, renk)
    if kimyasallar != "":
        deney._seçilenKimyasallar = kimyasallar.split(", ")

    # Temel Bilgiler
    st.write("Deney Adı:", ad)
    st.write("Renk:", renk)
    st.write("Tarih:", baslangic, "-", bitis)
    st.write("Hücre Hattı:", hucre_hatti if hucre_hatti != "" else "Seçilmedi")
    st.write("Besiyeri:", besiyeri if besiyeri != "" else "Seçilmedi")
    st.write("Kimyasallar:", kimyasallar if kimyasallar != "" else "Seçilmedi")

    if aktif_mi == 1:
        st.write("Durum: Aktif")
    else:
        st.write("Durum: Tamamlandı -", basarili_mi)

    st.write("---")

    # Aktif deneyse malzeme seçimi ve sonlandırma
    if aktif_mi == 1:
        hucre_listesi, besiyeri_listesi, kimyasal_listesi = Deney.malzemeleriGetir()

        st.write("Malzeme Seçimi")

        if len(hucre_listesi) > 0:
            secilen_hucre = st.selectbox("Hücre Hattı", hucre_listesi)
            if st.button("Hücre Hattını Kaydet"):
                deney.hücreHattıAta(secilen_hucre)
                st.rerun()

        if len(besiyeri_listesi) > 0:
            secilen_besiyeri = st.selectbox("Besiyeri", besiyeri_listesi)
            if st.button("Besiyerini Kaydet"):
                deney.besiyeri(secilen_besiyeri)
                st.rerun()

        if len(kimyasal_listesi) > 0:
            secilen_kimyasal = st.selectbox("Kimyasal", kimyasal_listesi)
            if st.button("Kimyasal Ekle"):
                deney.kimyasallar(secilen_kimyasal)
                st.rerun()

        st.write("---")

        # Deneyi Sonlandırma (IK-16)
        st.write("Deneyi Sonlandır")
        yeni_bitis = st.text_input("Bitiş Tarihi", bitis)
        sonuc_secimi = st.selectbox("Deney Sonucu", ["", "Başarılı", "Başarısız"])
        if st.button("Deneyi Sonlandır"):
            sonuc = deney.deneySonlandır(yeni_bitis, sonuc_secimi)
            if sonuc == True:
                st.rerun()

        st.write("---")

    # Deney Notları (IK-06, IK-07)
    st.write("Deney Notları")
    not_nesnesi = DeneyNotları(ad)
    yeni_not = st.text_area("Notunuz (En fazla 5000 karakter)", not_nesnesi.getNotIcerigi())
    if st.button("Notu Kaydet"):
        not_nesnesi.notGüncelle(yeni_not)