# Sabriye İdil Uçarlar - 260411302

import streamlit as st


def profil_ekrani(aktif_kullanici):
    st.title("Profilim")

    st.write("Kullanıcı Adı:", aktif_kullanici.kullanici_adi)
    st.write("Ad:", aktif_kullanici.ad)
    st.write("Soyad:", aktif_kullanici.soyad)

    st.write("---")
    st.write("Bilgileri Güncelle")

    ad = st.text_input("Yeni Ad", aktif_kullanici.ad)
    soyad = st.text_input("Yeni Soyad", aktif_kullanici.soyad)
    sifre = st.text_input("Yeni Şifre", type="password")

    if st.button("Güncelle"):
        sonuc, mesaj = aktif_kullanici.profilGuncelle(ad, soyad, sifre)
        if sonuc == True:
            st.success(mesaj)
        else:
            st.error(mesaj)