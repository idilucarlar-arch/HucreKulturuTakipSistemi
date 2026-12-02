# Fatma Nur Ahlatcık - 260411300
from datetime import date
import streamlit as st
from models.takvim import HucreTakvimi, GenelTakvim


def genel_takvim_ekrani():
    st.subheader("Genel Takvim (Özet Görünüm)")

    kullanici_id = st.session_state.get("kullanici_id", 2)
    genel_takvim = GenelTakvim()

    # Aktif deneylerin özet listesi
    st.write("**Aktif Deneylerim (Özet)**")
    ozetler = genel_takvim.aktif_deney_ozetlerini_getir(kullanici_id)

    if len(ozetler) == 0:
        st.info("Aktif deneyiniz bulunmuyor.")
    else:
        for d in ozetler:
            st.write(f"- #{d[0]} **{d[1]}** | Renk: {d[2]} | Tarih: {d[3]} - {d[4]}")

    st.divider()

    # Seçilen güne ait aktif deneyleri görme
    secilen_tarih = st.date_input("Tarih Seçin", value=date.today(), key="genel_tarih")
    if st.button("Günlük Deneyleri Göster", key="genel_gun_btn"):
        gunlukler = genel_takvim.gunluk_olaylari_getir(kullanici_id, secilen_tarih)
        if len(gunlukler) == 0:
            st.info("Bu tarihte aktif deneyiniz yok.")
        else:
            for g in gunlukler:
                st.write(f"- #{g[0]} **{g[1]}** (Renk: {g[2]})")

    st.divider()

    # İK-14 kuralını ekranda test edebilmek için detay girişi kontrolü
    st.write("**Genel Takvime Detaylı Bilgi Ekleme Testi (İK-14)**")
    detay_metni = st.text_input("Detaylı İşlem Bilgisi", key="genel_detay_input")
    if st.button("Genel Takvime Kaydet", key="genel_detay_btn"):
        basarili, mesaj = genel_takvim.olay_ozeti_ekle(detay_metni)
        if basarili:
            st.success(mesaj)
        else:
            st.error(mesaj)


def hucre_takvimi_ekrani():
    st.subheader("Hücre Takvimi (Deneye Özel İşlemler)")

    kullanici_id = st.session_state.get("kullanici_id", 2)
    hucre_takvimi = HucreTakvimi()

    deneyler = hucre_takvimi.kullanicinin_deneylerini_getir(kullanici_id)

    if len(deneyler) == 0:
        st.info("İşlem eklemek için önce aktif bir deney oluşturmalısınız.")
    else:
        secilen_deney = st.selectbox("Deney Seçin", deneyler, key="hucre_deney_sec")
        deney_id = secilen_deney[0]

        # Yeni işlem ekleme formu
        islem_tarihi = st.date_input("İşlem Tarihi", value=date.today(), key="hucre_tarih")
        islem_turu = st.selectbox(
            "İşlem İkonu / Türü",
            ["Seçilmedi", "Hücre Çözdürme", "Besiyeri Değişimi", "Pasajlama", "İnkübasyon", "Hücre Dondurma"],
            key="hucre_islem_turu"
        )
        aciklama = st.text_input("İşlem Notu / Açıklama", key="hucre_aciklama")

        if st.button("İşlemi Takvime Kaydet", key="hucre_kaydet_btn"):
            basarili, mesaj = hucre_takvimi.islem_ekle(
                deney_id,
                kullanici_id,
                islem_tarihi,
                islem_turu,
                aciklama
            )
            if basarili:
                st.success(mesaj)
            else:
                st.error(mesaj)

        st.divider()

        # Seçilen deneyin geçmiş işlemleri
        st.write("**Bu Deneyin Kayıtlı Takvim İşlemleri**")
        basarili, mesaj, islemler = hucre_takvimi.deney_islemlerini_getir(deney_id, kullanici_id)

        if not basarili:
            st.error(mesaj)
        elif len(islemler) == 0:
            st.info("Bu deney için henüz takvim işlemi eklenmemiş.")
        else:
            for islem in islemler:
                st.write(f"- **{islem[1]}** | İşlem: {islem[2]} | Not: {islem[3]}")

    # İK-08 kuralını ekranda test edebilmek için başka deney ID kontrolü
    with st.expander("Başka Deney Takvimine Erişim Testi (İK-08)"):
        test_deney_id = st.number_input("Deney Numarası (ID)", min_value=1, step=1, key="ik08_test_id")
        if st.button("Takvimi Görüntüle", key="ik08_test_btn"):
            basarili, mesaj, _ = hucre_takvimi.deney_islemlerini_getir(int(test_deney_id), kullanici_id)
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