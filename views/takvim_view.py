# Fatma Nur Ahlatcık - 260411300
from datetime import date
import streamlit as st
from models.takvim import HucreTakvimi, GenelTakvim


def genel_takvim_ekrani():
    st.subheader("Genel Takvim (Özet Görünüm)")

    kullanici_adi = st.session_state.get("kullanici_adi", "admin")
    genel_takvim = GenelTakvim()

    st.write("**Aktif Deneylerim (Özet)**")
    ozetler = genel_takvim.aktif_deney_ozetlerini_getir(kullanici_adi)

    if len(ozetler) == 0:
        st.info("Aktif deneyiniz bulunmuyor.")
    else:
        for d in ozetler:
            st.write(f"- **{d[0]}** | Renk: {d[1]} | Tarih: {d[2]} → {d[3]}")

    st.divider()

    secilen_tarih = st.date_input("Tarih Seçin", value=date.today(), key="genel_tarih")
    if st.button("Günlük Deneyleri Göster", key="genel_gun_btn"):
        gunlukler = genel_takvim.gunluk_olaylari_getir(kullanici_adi, secilen_tarih)
        if len(gunlukler) == 0:
            st.info("Bu tarihte aktif deneyiniz yok.")
        else:
            for g in gunlukler:
                st.write(f"- **{g[0]}** (Renk: {g[1]})")

    st.divider()

    st.write("**Genel Takvime Detaylı Bilgi Ekleme Kontrolü (İK-14)**")
    detay_metni = st.text_input("Detaylı İşlem Bilgisi", key="genel_detay_input")
    if st.button("Genel Takvime Kaydet", key="genel_detay_btn"):
        basarili, mesaj = genel_takvim.detay_girisi_kontrol(detay_metni)
        if basarili:
            st.success(mesaj)
        else:
            st.error(mesaj)


def hucre_takvimi_ekrani():
    st.subheader("Hücre Takvimi (Deneye Özel İşlemler)")

    kullanici_adi = st.session_state.get("kullanici_adi", "admin")
    hucre_takvimi = HucreTakvimi()

    deneyler = hucre_takvimi.kullanicinin_deneylerini_getir(kullanici_adi)

    if len(deneyler) == 0:
        st.info("İşlem eklemek için önce aktif bir deney oluşturmalısınız.")
    else:
        deney_isimleri = []
        for d in deneyler:
            deney_isimleri.append(d[0])

        secilen_deney = st.selectbox("Deney Seçin", deney_isimleri, key="hucre_deney_sec")

        islem_tarihi = st.date_input("İşlem Tarihi", value=date.today(), key="hucre_tarih")
        islem_adi = st.selectbox(
            "İşlem Türü",
            ["Seçilmedi", "Hücre Çözdürme", "Besiyeri Değişimi", "Pasajlama", "İnkübasyon", "Hücre Dondurma"],
            key="hucre_islem_turu"
        )
        icon_rengi = st.selectbox(
            "İkon Rengi",
            ["Kırmızı", "Mavi", "Yeşil", "Sarı", "Mor"],
            key="hucre_ikon_rengi"
        )
        aciklama = st.text_input("İşlem Notu / Açıklama", key="hucre_aciklama")

        if st.button("İşlemi Takvime Kaydet", key="hucre_kaydet_btn"):
            basarili, mesaj = hucre_takvimi.islem_ekle(
                secilen_deney,
                kullanici_adi,
                islem_tarihi,
                islem_adi,
                aciklama,
                icon_rengi
            )
            if basarili:
                st.success(mesaj)
            else:
                st.error(mesaj)

        st.divider()

        st.write("**Bu Deneyin Kayıtlı Takvim İşlemleri**")
        basarili, mesaj, islemler = hucre_takvimi.deney_islemlerini_getir(secilen_deney, kullanici_adi)

        if not basarili:
            st.error(mesaj)
        elif len(islemler) == 0:
            st.info("Bu deney için henüz takvim işlemi eklenmemiş.")
        else:
            for islem in islemler:
                st.write(f"- **{islem[0]}** | İşlem: {islem[1]} | İkon: {islem[3]} | Not: {islem[2]}")

    with st.expander("Başka Deney Takvimine Erişim Testi (İK-08)"):
        test_deney_adi = st.text_input("Erişilmek İstenen Deney Adı", key="ik08_test_ad")
        if st.button("Takvimi Görüntüle", key="ik08_test_btn"):
            basarili, mesaj, _ = hucre_takvimi.deney_islemlerini_getir(test_deney_adi.strip(), kullanici_adi)
            if basarili:
                st.success(mesaj)
            else:
                st.error(mesaj)


def takvim_ekrani():
    st.title("Takvim Yönetimi")
    sekme1, sekme2 = st.tabs(["Genel Takvim", "Hücre Takvimi"])

    with sekme1:
        genel_takvim_ekrani()

    with sekme2:
        hucre_takvimi_ekrani()