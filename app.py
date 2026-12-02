# Sabriye İdil Uçarlar - 260411302

import streamlit as st
from database import veritabanini_baslat
from views.auth_view import giris_kayit_ekrani
from views.profil_view import profil_ekrani
from views.deney_listesi_view import deney_listesi_ekrani
from views.deney_detay_view import deney_detay_ekrani
from views.yapilacaklar_view import yapilacaklar_ekrani

veritabanini_baslat()

if "aktif_kullanici" not in st.session_state:
    giris_kayit_ekrani()
else:
    kullanici = st.session_state["aktif_kullanici"]

    st.sidebar.title("Menü")

    secenekler = ["Deneylerim", "Deney Detayı", "Yapılacaklar Listesi", "Profilim"]
    sayfa = st.sidebar.radio("Sayfalar", secenekler)

    if st.sidebar.button("Çıkış Yap"):
        st.session_state.clear()
        st.rerun()

    if sayfa == "Deneylerim":
        deney_listesi_ekrani(kullanici)

    if sayfa == "Deney Detayı":
        deney_detay_ekrani(kullanici)

    if sayfa == "Yapılacaklar Listesi":
        yapilacaklar_ekrani(kullanici)

    if sayfa == "Profilim":
        profil_ekrani(kullanici)