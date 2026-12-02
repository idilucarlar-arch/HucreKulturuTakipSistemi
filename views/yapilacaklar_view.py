# Sabriye İdil Uçarlar - 260411302
# Yapılacaklar Listesi Ekranı

import streamlit as st
from models.yapilacaklar import YapilacaklarListesi


def yapilacaklar_ekrani(aktif_kullanici):
    st.header("Yapılacaklar Listesi")
    liste = YapilacaklarListesi(aktif_kullanici.kullanici_adi)

    yeni_gorev = st.text_input("Yeni görev yazın", key="yeni_gorev_input")
    if st.button("Görev Ekle"):
        if liste.gorevEkle(yeni_gorev):
            st.rerun()

    st.divider()

    gorevler = liste.gorevleriGetir()
    if len(gorevler) == 0:
        st.info("Henüz yapılacak bir göreviniz yok.")
        return

    for gorev_id, gorev, tamamlandi_mi in gorevler:
        col1, col2, col3 = st.columns([4, 2, 1])

        with col1:
            
            # IK-11: Tamamlandı işaretlenen görev listeden otomatik silinir
            if st.checkbox(gorev, key=f"tamamla_{gorev_id}"):
                liste.gorevTamamla(gorev_id)
                st.rerun()

        with col2:
            with st.expander("Düzenle"):
                yeni_metin = st.text_input("Güncel görev", value=gorev, key=f"duzenle_{gorev_id}")
                if st.button("Kaydet", key=f"kaydet_{gorev_id}"):
                    if liste.gorevDuzenle(gorev_id, yeni_metin):
                        st.rerun()

        with col3:
            if st.button("Sil", key=f"sil_{gorev_id}"):
                liste.gorevSil(gorev_id)
                st.rerun()