# Sabriye İdil Uçarlar - 260411302
# Fatma Nur Ahlatcık - 260411300

import streamlit as st
from database import veritabanini_baslat
from views.auth_view import giris_kayit_ekrani
from views.profil_view import profil_ekrani
from views.deney_listesi_view import deney_listesi_ekrani
from views.deney_detay_view import deney_detay_ekrani
from views.yapilacaklar_view import yapilacaklar_ekrani
from views.yeni_deney_view import yeni_deney_ekrani
from views.takvim_view import takvim_ekrani
from views.yonetici_view import yonetici_ekrani

veritabanini_baslat()

if "aktif_kullanici" not in st.session_state:
    giris_kayit_ekrani()
else:
    kullanici = st.session_state["aktif_kullanici"]

    # İdil'in giriş nesnesinden kullanıcı adı ve rolü senin ekranlarına aktarır
    st.session_state["kullanici_adi"] = kullanici.kullanici_adi
    st.session_state["rol"] = kullanici.rol

    st.sidebar.title("Menü")
    st.sidebar.write("Kullanıcı:", kullanici.kullanici_adi)
    st.sidebar.write("Rol:", kullanici.rol)

    secenekler = [
        "Deneylerim",
        "Yeni Deney Oluştur",
        "Deney Detayı",
        "Takvimler (Genel & Hücre)",
        "Yapılacaklar Listesi",
        "Profilim",
        "Yönetici Paneli"
    ]
    sayfa = st.sidebar.radio("Sayfalar", secenekler)

    if st.sidebar.button("Çıkış Yap"):
        kullanici.çıkışYap()
        st.session_state.clear()
        st.rerun()

    if sayfa == "Deneylerim":
        deney_listesi_ekrani(kullanici)

    elif sayfa == "Yeni Deney Oluştur":
        yeni_deney_ekrani()

    elif sayfa == "Deney Detayı":
        deney_detay_ekrani(kullanici)

    elif sayfa == "Takvimler (Genel & Hücre)":
        takvim_ekrani()

    elif sayfa == "Yapılacaklar Listesi":
        yapilacaklar_ekrani(kullanici)

    elif sayfa == "Profilim":
        profil_ekrani(kullanici)

    elif sayfa == "Yönetici Paneli":
        yonetici_ekrani()