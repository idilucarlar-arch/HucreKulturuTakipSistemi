# Sabriye İdil Uçarlar - 260411302
# Hücre Kültürü Takip Sistemi - SQLite Veritabanı Modülü

import sqlite3

DB_ADI = "hucre_kulturu.db"


def baglanti_al():
    conn = sqlite3.connect(DB_ADI)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def veritabanini_baslat():
    conn = baglanti_al()
    cursor = conn.cursor()

    # 1. Kullanıcılar tablosu (IK-01, IK-02, IK-03, IK-13)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS "kullanicilar" (
            "ad"            TEXT NOT NULL,
            "soyad"         TEXT NOT NULL,
            "kullanici_adi" TEXT NOT NULL UNIQUE,
            "sifre"         TEXT NOT NULL,
            "rol"           TEXT NOT NULL DEFAULT 'arastirmaci',
            "onayli_mi"     INTEGER NOT NULL DEFAULT 0,
            "arsivlendi_mi" INTEGER NOT NULL DEFAULT 0,
            PRIMARY KEY("kullanici_adi")
        )
    """)

    # 2. Hücre Hattı tablosu (IK-12, IK-13)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS "hücre_hattı" (
            "hücreHattı_adi" TEXT NOT NULL UNIQUE,
            "arsivlendi_mi"  INTEGER NOT NULL DEFAULT 0,
            PRIMARY KEY("hücreHattı_adi")
        )
    """)

    # 3. Besiyeri tablosu (IK-12, IK-13)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS "besiyeri" (
            "besiyeri_adi"  TEXT NOT NULL UNIQUE,
            "arsivlendi_mi" INTEGER NOT NULL DEFAULT 0,
            PRIMARY KEY("besiyeri_adi")
        )
    """)

    # 4. Kimyasallar tablosu (IK-12, IK-13)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS "kimyasallar" (
            "kimyasal_adi"  TEXT NOT NULL UNIQUE,
            "arsivlendi_mi" INTEGER NOT NULL DEFAULT 0,
            PRIMARY KEY("kimyasal_adi")
        )
    """)

    # 5. Deneyler tablosu (IK-04, IK-05, IK-08, IK-09, IK-10, IK-15, IK-16)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS "deneyler" (
            "deney_adi"     TEXT NOT NULL UNIQUE,
            "kullanici_adi" TEXT NOT NULL,
            "renk"          TEXT NOT NULL,
            "başlangic"     TEXT NOT NULL,
            "bitiş"         TEXT NOT NULL,
            "hucre_hatti"   TEXT NOT NULL DEFAULT '',
            "besiyeri"      TEXT NOT NULL DEFAULT '',
            "kimyasallar"   TEXT NOT NULL DEFAULT '',
            "aktif_mi"      INTEGER NOT NULL DEFAULT 1,
            "basarili_mi"   TEXT DEFAULT NULL,
            PRIMARY KEY("deney_adi"),
            FOREIGN KEY("kullanici_adi") REFERENCES "kullanicilar"("kullanici_adi")
        )
    """)

    # 6. Deney Notları tablosu (IK-06, IK-07)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS "deneyNotlari" (
            "deney_adi"   TEXT NOT NULL UNIQUE,
            "not_icerigi" TEXT DEFAULT '',
            PRIMARY KEY("deney_adi"),
            FOREIGN KEY("deney_adi") REFERENCES "deneyler"("deney_adi")
        )
    """)

    # 7. Hücre Takvimi tablosu (IK-14)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS "hucreTakvimi" (
            "deney_Adi"    TEXT NOT NULL,
            "islem_tarihi" TEXT NOT NULL,
            "islem_adı"    TEXT NOT NULL,
            "aciklama"     TEXT DEFAULT '',
            "icon_rengi"   TEXT NOT NULL DEFAULT 'Kırmızı',
            FOREIGN KEY("deney_Adi") REFERENCES "deneyler"("deney_adi")
        )
    """)

    # 8. Yapılacaklar Listesi tablosu (IK-08, IK-11)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS "yapılacaklarıListesi" (
            "kullanici_adi" TEXT NOT NULL,
            "gorev"         TEXT NOT NULL,
            "tamamlandı_mı" INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY("kullanici_adi") REFERENCES "kullanicilar"("kullanici_adi")
        )
    """)

    # 9. Genel Takvim tablosu (IK-14 - Fatma Nur'un modülü için)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS "genelTakvim" (
            "kullanici_adi" TEXT NOT NULL,
            "deney_adi"     TEXT NOT NULL,
            "tarih"         TEXT NOT NULL,
            "renk"          TEXT NOT NULL,
            FOREIGN KEY("kullanici_adi") REFERENCES "kullanicilar"("kullanici_adi"),
            FOREIGN KEY("deney_adi") REFERENCES "deneyler"("deney_adi")
        )
    """)

    # Varsayılan Yönetici hesabı (zaten varsa tekrar eklemez)
    cursor.execute("""
        INSERT OR IGNORE INTO "kullanicilar" (ad, soyad, kullanici_adi, sifre, rol, onayli_mi)
        VALUES ('Sistem', 'Yöneticisi', 'admin', 'admin1234', 'yonetici', 1)
    """)

    # Başlangıç laboratuvar verileri
    for hat in ["A549", "HeLa", "MCF-7"]:
        cursor.execute('INSERT OR IGNORE INTO "hücre_hattı" ("hücreHattı_adi") VALUES (?)', (hat,))

    for b in ["DMEM", "RPMI-1640", "MEM"]:
        cursor.execute('INSERT OR IGNORE INTO "besiyeri" ("besiyeri_adi") VALUES (?)', (b,))

    for k in ["Tripsin-EDTA", "PBS Tamponu", "FBS (%10)", "Penisilin-Streptomisin"]:
        cursor.execute('INSERT OR IGNORE INTO "kimyasallar" ("kimyasal_adi") VALUES (?)', (k,))

    conn.commit()
    conn.close()


if __name__ == "__main__":
    veritabanini_baslat()
    print("Veritabanı ve tablolar başarıyla oluşturuldu.")