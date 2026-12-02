# Fatma Nur Ahlatcık - 260411300
import streamlit as st
from models.yonetici import Yonetici, HucreHatti, Besiyeri, Kimyasal


def yonetici_ekrani():
    st.title("Yönetici Paneli")

    rol = st.session_state.get("rol", "arastirmaci")
    st.write("Aktif Rolünüz:", rol)

    yonetici = Yonetici()
    hucre_hatti = HucreHatti()
    besiyeri = Besiyeri()
    kimyasal = Kimyasal()

    sekme1, sekme2, sekme3, sekme4 = st.tabs([
        "Hesap Onayı",
        "Hücre Hatları",
        "Besiyerleri",
        "Kimyasallar"
    ])

    # 1. SEKME: HESAP ONAYI (İK-03)
    with sekme1:
        st.subheader("Onay Bekleyen Kullanıcılar")
        onaysizlar = yonetici.onaysiz_kullanicilari_getir()

        if len(onaysizlar) == 0:
            st.info("Onay bekleyen kullanıcı yok.")
        else:
            kullanici_adlari = []
            for kisi in onaysizlar:
                st.write(f"- **{kisi[0]}** ({kisi[1]} {kisi[2]})")
                kullanici_adlari.append(kisi[0])

            secilen_kullanici = st.selectbox("Onaylanacak Kullanıcı", kullanici_adlari, key="onay_sec")
            if st.button("Hesabı Onayla", key="onay_btn"):
                basarili, mesaj = yonetici.hesap_onayla(secilen_kullanici, rol)
                if basarili:
                    st.success(mesaj)
                else:
                    st.error(mesaj)

    # 2. SEKME: HÜCRE HATLARI (İK-12, İK-13)
    with sekme2:
        st.subheader("Yeni Hücre Hattı Ekle")
        yeni_hat = st.text_input("Hücre Hattı Adı", key="hat_ekle_input")
        if st.button("Hücre Hattı Ekle", key="hat_ekle_btn"):
            basarili, mesaj = hucre_hatti.ekle(yeni_hat, rol)
            if basarili:
                st.success(mesaj)
            else:
                st.error(mesaj)

        st.divider()
        st.subheader("Mevcut Hücre Hatları")
        hat_listesi = []
        for satir in hucre_hatti.listele():
            hat_listesi.append(satir[0])

        if len(hat_listesi) == 0:
            st.info("Kayıtlı aktif hücre hattı yok.")
        else:
            secilen_hat = st.selectbox("İşlem Yapılacak Hücre Hattı", hat_listesi, key="hat_sec")
            guncel_hat_adi = st.text_input("Yeni Ad", key="hat_guncelle_input")

            if st.button("Adını Güncelle", key="hat_guncelle_btn"):
                basarili, mesaj = hucre_hatti.hat_adi_guncelle(secilen_hat, guncel_hat_adi, rol)
                if basarili:
                    st.success(mesaj)
                else:
                    st.error(mesaj)

            if st.button("Sil (Arşive Al)", key="hat_sil_btn"):
                basarili, mesaj = hucre_hatti.hat_sil(secilen_hat, rol)
                if basarili:
                    st.success(mesaj)
                else:
                    st.error(mesaj)

        st.subheader("Arşivlenen Hücre Hatları (İK-13)")
        arsiv_hatlar = hucre_hatti.arsivdekileri_listele()
        if len(arsiv_hatlar) == 0:
            st.write("Arşivde kayıt yok.")
        else:
            for kayit in arsiv_hatlar:
                st.write(f"- {kayit[0]} (Arşivde)")

    # 3. SEKME: BESİYERLERİ (İK-12, İK-13)
    with sekme3:
        st.subheader("Yeni Besiyeri Ekle")
        yeni_besiyeri = st.text_input("Besiyeri Adı", key="besiyeri_ekle_input")
        if st.button("Besiyeri Ekle", key="besiyeri_ekle_btn"):
            basarili, mesaj = besiyeri.ekle(yeni_besiyeri, rol)
            if basarili:
                st.success(mesaj)
            else:
                st.error(mesaj)

        st.divider()
        st.subheader("Mevcut Besiyerleri")
        besiyeri_listesi = []
        for satir in besiyeri.listele():
            besiyeri_listesi.append(satir[0])

        if len(besiyeri_listesi) == 0:
            st.info("Kayıtlı aktif besiyeri yok.")
        else:
            secilen_besiyeri = st.selectbox("İşlem Yapılacak Besiyeri", besiyeri_listesi, key="besiyeri_sec")
            guncel_besiyeri_adi = st.text_input("Yeni Ad", key="besiyeri_guncelle_input")

            if st.button("Adını Güncelle", key="besiyeri_guncelle_btn"):
                basarili, mesaj = besiyeri.besiyeri_adi_guncelle(secilen_besiyeri, guncel_besiyeri_adi, rol)
                if basarili:
                    st.success(mesaj)
                else:
                    st.error(mesaj)

            if st.button("Sil (Arşive Al)", key="besiyeri_sil_btn"):
                basarili, mesaj = besiyeri.besiyeri_sil(secilen_besiyeri, rol)
                if basarili:
                    st.success(mesaj)
                else:
                    st.error(mesaj)

        st.subheader("Arşivlenen Besiyerleri (İK-13)")
        arsiv_besiyerleri = besiyeri.arsivdekileri_listele()
        if len(arsiv_besiyerleri) == 0:
            st.write("Arşivde kayıt yok.")
        else:
            for kayit in arsiv_besiyerleri:
                st.write(f"- {kayit[0]} (Arşivde)")

    # 4. SEKME: KİMYASALLAR (İK-12, İK-13)
    with sekme4:
        st.subheader("Yeni Kimyasal Ekle")
        yeni_kimyasal = st.text_input("Kimyasal Adı", key="kimyasal_ekle_input")
        if st.button("Kimyasal Ekle", key="kimyasal_ekle_btn"):
            basarili, mesaj = kimyasal.ekle(yeni_kimyasal, rol)
            if basarili:
                st.success(mesaj)
            else:
                st.error(mesaj)

        st.divider()
        st.subheader("Mevcut Kimyasallar")
        kimyasal_listesi = []
        for satir in kimyasal.listele():
            kimyasal_listesi.append(satir[0])

        if len(kimyasal_listesi) == 0:
            st.info("Kayıtlı aktif kimyasal yok.")
        else:
            secilen_kimyasal = st.selectbox("İşlem Yapılacak Kimyasal", kimyasal_listesi, key="kimyasal_sec")
            guncel_kimyasal_adi = st.text_input("Yeni Ad", key="kimyasal_guncelle_input")

            if st.button("Adını Güncelle", key="kimyasal_guncelle_btn"):
                basarili, mesaj = kimyasal.kimyasal_adi_guncelle(secilen_kimyasal, guncel_kimyasal_adi, rol)
                if basarili:
                    st.success(mesaj)
                else:
                    st.error(mesaj)

            if st.button("Sil (Arşive Al)", key="kimyasal_sil_btn"):
                basarili, mesaj = kimyasal.kimyasal_sil(secilen_kimyasal, rol)
                if basarili:
                    st.success(mesaj)
                else:
                    st.error(mesaj)

        st.subheader("Arşivlenen Kimyasallar (İK-13)")
        arsiv_kimyasallar = kimyasal.arsivdekileri_listele()
        if len(arsiv_kimyasallar) == 0:
            st.write("Arşivde kayıt yok.")
        else:
            for kayit in arsiv_kimyasallar:
                st.write(f"- {kayit[0]} (Arşivde)")