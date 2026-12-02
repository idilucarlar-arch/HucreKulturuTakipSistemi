# Sabriye İdil Uçarlar - 260411302

import streamlit as st
from models.deney import Deney


def deney_listesi_ekrani(aktif_kullanici):
    st.title("Deneylerim ve Arama")

    # Deney Arama (IK-05)
    st.write("Deney Ara")
    aranan = st.text_input("Deney Adı")

    if st.button("Ara"):
        sonuclar = Deney.deneyAra(aktif_kullanici.kullanici_adi, aranan)
        if len(sonuclar) > 0:
            st.success("Deney bulundu.")
            for ad, renk, baslangic, bitis, aktif_mi, basarili_mi in sonuclar:
                if aktif_mi == 1:
                    durum = "Aktif"
                else:
                    durum = "Tamamlandı - " + str(basarili_mi)
                st.write(ad, "| Renk:", renk, "| Tarih:", baslangic, "-", bitis, "| Durum:", durum)

    st.write("---")

    # Aktif ve Geçmiş Deneyler
    secim = st.radio("Deney Listesi", ["Aktif Deneylerim", "Geçmiş Deneylerim"])

    if secim == "Aktif Deneylerim":
        aktifler = Deney.aktifDeneyleriGetir(aktif_kullanici.kullanici_adi)
        if len(aktifler) == 0:
            st.write("Aktif deneyiniz yok.")
        else:
            for ad, renk, baslangic, bitis, hucre_hatti, besiyeri, kimyasallar in aktifler:
                st.write("Deney Adı:", ad, "| Renk:", renk, "| Tarih:", baslangic, "-", bitis)
                if st.button("Detaya Git - " + ad):
                    st.session_state["secili_deney_adi"] = ad
                    st.success("Deney seçildi. Sol menüden Deney Detayı sayfasına geçebilirsiniz.")

    else:
        gecmisler = Deney.geçmişDeneyleriGetir(aktif_kullanici.kullanici_adi)
        if len(gecmisler) == 0:
            st.write("Geçmiş deneyiniz yok.")
        else:
            for ad, renk, baslangic, bitis, sonuc in gecmisler:
                st.write("Deney Adı:", ad, "| Renk:", renk, "| Tarih:", baslangic, "-", bitis, "| Sonuç:", sonuc)
                if st.button("Detaya Git - " + ad):
                    st.session_state["secili_deney_adi"] = ad
                    st.success("Deney seçildi. Sol menüden Deney Detayı sayfasına geçebilirsiniz.")