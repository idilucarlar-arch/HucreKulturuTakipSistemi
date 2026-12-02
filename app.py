# Hücre Kültürü Takip Sistemi - Ana Uygulama Dosyası
import streamlit as st
from database import veritabanini_baslat, baglanti_al
from views.yonetici_view import yonetici_ekrani
from views.takvim_view import takvim_ekrani
from views.yeni_deney_view import yeni_deney_ekrani

# Uygulama açıldığında tablolar ve varsayılan veriler hazır olsun
veritabanini_baslat()

# Oturum bilgilerini başlat
if "giris_yapildi" not in st.session_state:
    st.session_state["giris_yapildi"] = False
    st.session_state["kullanici_adi"] = ""
    st.session_state["rol"] = ""


def basit_giris_ekrani():
    st.title("Hücre Kültürü Takip Sistemi")
    st.subheader("Sisteme Giriş")

    kullanici_adi = st.text_input("Kullanıcı Adı")
    sifre = st.text_input("Şifre", type="password")

    if st.button("Giriş Yap"):
        baglanti = baglanti_al()
        imlec = baglanti.cursor()
        imlec.execute(
            'SELECT "kullanici_adi", "rol", "onayli_mi", "arsivlendi_mi" FROM "kullanicilar" WHERE "kullanici_adi" = ? AND "sifre" = ?',
            (kullanici_adi.strip(), sifre)
        )
        kullanici = imlec.fetchone()
        baglanti.close()

        if kullanici is None:
            st.error("Kullanıcı adı veya şifre hatalı.")
        elif kullanici[3] == 1:
            st.error("Bu hesap arşivlenmiştir.")
        elif kullanici[2] == 0:
            # İK-03: Yönetici onaylamadan giriş yapılamaz.
            st.error("Giriş reddedildi (İK-03): Hesabınız henüz Yönetici tarafından onaylanmadı.")
        else:
            st.session_state["giris_yapildi"] = True
            st.session_state["kullanici_adi"] = kullanici[0]
            st.session_state["rol"] = kullanici[1]
            st.rerun()

    st.info("Varsayılan Yönetici Girişi → Kullanıcı Adı: **admin** | Şifre: **admin1234**")


# Giriş yapılmadıysa giriş ekranını, yapıldıysa sol menüyü göster
if not st.session_state["giris_yapildi"]:
    basit_giris_ekrani()
else:
    st.sidebar.title("Menü")
    st.sidebar.write("Kullanıcı:", st.session_state["kullanici_adi"])
    st.sidebar.write("Rol:", st.session_state["rol"])

    secilen_sayfa = st.sidebar.radio(
        "Sayfa Seçin",
        [
            "Yeni Deney Oluştur",
            "Takvimler (Genel & Hücre)",
            "Yönetici Paneli"
            # İdil kendi sayfalarını buraya ekleyebilir
        ]
    )

    if st.sidebar.button("Çıkış Yap"):
        st.session_state["giris_yapildi"] = False
        st.session_state["kullanici_adi"] = ""
        st.session_state["rol"] = ""
        st.rerun()

    if secilen_sayfa == "Yeni Deney Oluştur":
        yeni_deney_ekrani()
    elif secilen_sayfa == "Takvimler (Genel & Hücre)":
        takvim_ekrani()
    elif secilen_sayfa == "Yönetici Paneli":
        yonetici_ekrani()