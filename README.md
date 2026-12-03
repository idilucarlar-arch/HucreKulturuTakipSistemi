# Hücre Kültürü Takip Sistemi

Yazılım Geliştirmenin Temelleri dersi final projesi kapsamında geliştirilen, araştırmacıların hücre kültürü deneylerini, takvim işlemlerini, yapılacaklar listelerini ve laboratuvar bileşenlerini yönetebildiği web tabanlı takip sistemidir.

## Grup Üyeleri
- Fatma Nur Ahlatcık (260411300)
- Sabriye İdil Uçarlar (260411302)

## Kullanılan Teknolojiler
- **Programlama Dili:** Python 3
- **Kullanıcı Arayüzü:** Streamlit
- **Veritabanı:** SQLite (`sqlite3` — Python standart kütüphanesi)

## Proje Klasör Yapısı
- `app.py`: Ana uygulama dosyası ve sayfa yönlendirmeleri
- `database.py`: SQLite bağlantı yönetimi ve veritabanı oluşturma betiği
- `models/`: İş mantığı sınıfları ve iş kuralları
- `views/`: Streamlit arayüz ekranları
- `requirements.txt`: Gerekli Python kütüphanesi (`streamlit`)

## Kurulum ve Çalıştırma
1. Proje klasöründe terminali açın ve gerekli kütüphaneyi yükleyin:
   ```bash
   pip install -r requirements.txt