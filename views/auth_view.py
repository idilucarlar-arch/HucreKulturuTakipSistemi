# Sabriye İdil Uçarlar - 260411302
# Giriş Yapma ve Kayıt Olma Ekranı

import streamlit as st  # type: ignore[import-not-found]
from models.kullanici import Kullanici

def giris_kayit_ekrani():
    st.title("Hücre Kültürü Takip Sistemi")

    giris_tab, kayit_tab = st.tabs(["Giriş Yap", "Kayıt Ol"])

    with giris_tab:
        k_adi = st.text_input("Kullanıcı Adı")
        sifre = st.text_input("Şifre", type="password")

        if st.button("Giriş Yap"):
            k = Kullanici()
            basarili, mesaj = k.girisYap(k_adi, sifre)

            if basarili:
                st.session_state["aktif_kullanici"] = k
                st.rerun()
            else:
                st.error(mesaj)


    with kayit_tab:
        ad = st.text_input("Ad")
        soyad = st.text_input("Soyad")
        yeni_k_adi = st.text_input("Yeni Kullanıcı Adı")
        yeni_sifre = st.text_input("Yeni Şifre (En az 8 karakter)", type="password")

        if st.button("Kayıt Ol"):
            k = Kullanici()
            basarili, mesaj = k.kayitOl(ad, soyad, yeni_k_adi, yeni_sifre)

        if basarili:
                st.success(mesaj)
        else:
                # IK-01 (alınmış kullanıcı adı) veya IK-02 (kısa şifre) hatasını gösterir
                st.error(mesaj)