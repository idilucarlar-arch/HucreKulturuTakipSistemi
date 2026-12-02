# Sabriye İdil Uçarlar - 260411302

import streamlit as st
from models.yapilacaklar import YapilacaklarListesi


def yapilacaklar_ekrani(aktif_kullanici):
    st.title("Yapılacaklar Listesi")
    liste = YapilacaklarListesi(aktif_kullanici.kullanici_adi)

    # Yeni görev ekleme
    yeni_gorev = st.text_input("Yeni Görev")
    if st.button("Görev Ekle"):
        sonuc = liste.gorevEkle(yeni_gorev)
        if sonuc == True:
            st.rerun()

    st.write("---")

    gorevler = liste.gorevleriGetir()
    if len(gorevler) == 0:
        st.write("Henüz yapılacak bir göreviniz yok.")
    else:
        for gorev_id, gorev, tamamlandi_mi in gorevler:
            
            # IK-11: Tamamlandı işaretlenen görev listeden otomatik silinir.
            if st.checkbox(gorev, key="tamamla_" + str(gorev_id)):
                liste.gorevTamamla(gorev_id)
                st.rerun()

            yeni_metin = st.text_input("Görevi Düzenle", gorev, key="duzenle_" + str(gorev_id))
            if st.button("Kaydet", key="kaydet_" + str(gorev_id)):
                sonuc = liste.gorevDuzenle(gorev_id, yeni_metin)
                if sonuc == True:
                    st.rerun()

            if st.button("Sil", key="sil_" + str(gorev_id)):
                liste.gorevSil(gorev_id)
                st.rerun()

            st.write("---")