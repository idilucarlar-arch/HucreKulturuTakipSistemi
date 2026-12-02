# Sabriye İdil Uçarlar - 260411302

import streamlit as st
from models.kullanici import Kullanici


def giris_kayit_ekrani():
    st.title("Hücre Kültürü Takip Sistemi")

    secim = st.radio("Seçim Yapın", ["Giriş Yap", "Kayıt Ol"])

    if secim == "Giriş Yap":
        st.write("Giriş Bilgileri")
        k_adi = st.text_input("Kullanıcı Adı")
        sifre = st.text_input("Şifre", type="password")

        if st.button("Giriş Yap"):
            k = Kullanici()
            sonuc = k.girişYap(k_adi, sifre)
            if sonuc == True:
                st.session_state["aktif_kullanici"] = k
                st.rerun()

    else:
        st.write("Kayıt Bilgileri")
        ad = st.text_input("Ad")
        soyad = st.text_input("Soyad")
        k_adi = st.text_input("Kullanıcı Adı")
        sifre = st.text_input("Şifre", type="password")

        if st.button("Kayıt Ol"):
            k = Kullanici()
            k.kayıtOl(ad, soyad, k_adi, sifre)