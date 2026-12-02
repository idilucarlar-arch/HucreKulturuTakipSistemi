''' Sabriye İdil Uçarlar - 26041102 
Kullanıcı, yönetici, deney, deney notları ve deney takvimi sınıfları için yapılan iş kurallarının testi.'''

print("Sabriye İdil Uçarlar - 26041102")

#Kullanıcı sınıfı için test
import importlib
try:
    Kullanıcı = importlib.import_module("kullanici").Kullanıcı
except ModuleNotFoundError:
    Kullanıcı = importlib.import_module("kullanıcı").Kullanıcı
print("Kayıt olma testi")

#IK-01:Kullanıcı adı benzersiz olmalıdır.

print("IK-01: Başarılı durum")
deneme=Kullanıcı.kayıtOl("idil","şifre123")
deneme.getKullanıcıAdı()
print("Giriş başarılı")

print("IK-01: Başarısız durum")
deneme2=Kullanıcı.kayıtOl("idil","87654321")
print("Giriş başarısız")

#IK-02:Şifre en az 8 karakterli olmalıdır.
print("IK-02: Başarılı durum")
deneme3=Kullanıcı.kayıtOl("ayşe","şifre123")
deneme3.getKullanıcıAdı()
print("Giriş başarılı")

print("IK-02: Başarısız durum")
deneme4=Kullanıcı.kayıtOl("ayşe1","şifre")
print("Giriş başarısız")

print("Giriş yapma testi")

#Doğru şifre veya doğru kullanıcı adı girildiğinde giriş yapılabilir.
deneme.girişYap("idil","şifre123")
print("Giriş başarılı")

#Başarısız durum: Yanlış şifre veya kullanıcı adı girildiğinde giriş yapılamaz.
deneme.girişYap("ayşe","yanlışşifre")
print("Giriş başarısız")

print("Profil güncelleme testi")

#Kısa şifre girildiğinde profil güncelleme başarısız olur.
deneme.profilGüncelle("idil","yenişifre")
print("Profil güncelleme başarılı")

deneme.profilGüncelle("idil","yeni")
print("Profil güncelleme başarısız")

print("Çıkış yapma testi")
deneme.çıkışYap()
print("Çıkış yapıldı")

#Yönetici sınıfı için test:
try:
    Yönetici = importlib.import_module("yonetici").Yönetici
except ModuleNotFoundError:
    Yönetici = importlib.import_module("yönetici").Yönetici

print("Yönetici sınıfı testleri")
admin = Yönetici("admin_idil", "admin1234", "Tam Yetki")
admin.girişYap("admin_idil", "admin1234")
print("Yönetici girişi başarılı")

print("IK-03: Yeni kayıt olan bir hesap Yönetici tarafından onaylanmadan sisteme giriş yapamaz.")

admin._onayla = True
onay_durum = admin.hesapOnayla("idil")
if onay_durum:
    print("Hesap onaylandı")
else:
    print("Hesap onaylanmadı")

print("IK-12: Hücre hattı, besiyeri ve kimyasallar ekleyip çıkarmayı sadece yönetici yapabilir.")
admin.hücreHattı.append("HeLa")
print("Hücre hattı eklendi")
admin.besiyeri.append("DMEM")
print("Besiyeri eklendi")
admin.kimyasallar.append("PBS")
print("Kimyasal eklendi")

print("IK-13:IK-13) Yönetici tarafından silinen hiçbir veri kalıcı olarak silinmez")
admin.veriArşivle("HeLa", True)

#Deney sınıfı için test:
Deney = importlib.import_module("deney").Deney
print("Deney sınıfı testleri")
print("IK-09: Araştırmacı yeni deney oluştururken deneyine isim vermek zorundadır.")
deney1 = Deney.deneyOluştur("Deney 1", "2026-11-01", "2026-11-10", "Mavi")
print("Deney oluşturuldu")
deney1=Deney.deneyOluştur(" ", "2026-11-05", "2026-11-15", "Mavi")

print("IK-04: Başlangıç tarihi bitiş tarihinden önce olmalıdır.")
deney3=Deney.deneyOluştur("Deney 3", "2026-11-05", "2026-11-15", "Yeşil")
print("Deney oluşturuldu")
deney3=Deney.deneyOluştur("Deney 3", "2026-11-20", "2026-10-05", "Kırmızı")

print("IK-10: Araştırmacının aynı anda birden fazla aktif deneyi olabilir.")
deney4=Deney.deneyOluştur("Deney 4", "2026-11-05", "2026-11-15", "Sarı")
deney5=Deney.deneyOluştur("Deney 5", "2026-11-10", "2026-11-20", "Mor")
len(Deney.aktif_deneyler)
print("Deneyler kaydedildi")

print("IK-15: Aktif deneylerin renk ikonları birbirinden farklı olmak zorundadır.")
deney6=Deney.deneyOluştur("Deney 6", "2026-11-15", "2026-11-25", "Siyah")
deney7=Deney.deneyOluştur("Deney 7", "2026-11-20", "2026-11-30", "Siyah")

deney5.hücreHattıAta("HeLa")
deney5.besiyeri("DMEM")
deney5.kimyasallar("Trypsin")
deney5.kimyasallar("PBS")

print("IK-16: Başarılı/Başarısız seçeneği işaretlenmediği sürece Geçmiş Deneylerim kısmında görüntülenemez.")
deney5.deneySonlandır("2026-11-10", True)

deney5.deneySonlandır("2026-11-10", None)
print("Deney sonlandırılamadı")

#Deney notları sınıfı için test:
for modül_adı in ("deneyNotlari", "deneynotlari", "deney_notlari", "deneyNotları", "deney_notları"):
    try:
        DeneyNotları = importlib.import_module(modül_adı).DeneyNotları
        break
    except ModuleNotFoundError as hata:
        if hata.name != modül_adı:
            raise
print("Deney notları sınıfı testleri")
print("IK-06: Deney Notları sekmesine yalnızca metinsel notlar girilebilir.")
not1 = DeneyNotları("hücreler sağlıklı ve her iki günde bir besiyeri değiştirildi")
print("Deney notları oluşturuldu")
not2 = DeneyNotları(12345)

print("IK-07: Deney Notları sekmesine bir deney özelinde yalnızca 5000 karakter kullanılabilir")
not3= DeneyNotları("a" * 5000)
print("Deney notları oluşturuldu")
not4= DeneyNotları("a" * 5001)

#Deney Takvimi için test:
print("Deney takvimi sınıfı testleri")
for modül_adı in ("hucretakvimi", "hücretakvimi", "hucre_takvimi", "hücre_takvimi"):
    try:
        HücreTakvimi = importlib.import_module(modül_adı).HücreTakvimi
        break
    except ModuleNotFoundError as hata:
        if hata.name != modül_adı:
            raise

print("IK-14: Detaylı deney bilgileri (pasaj, besiyeri değişimi vb.) yalnızca özel Hücre Takvimine girilir.")
işlem1 = HücreTakvimi(11, 2026)
işlem1.işlemEkle("2026-11-05", "Besiyeri değişimi yapıldı", "Besiyeri Değişimi")

işlem2 = HücreTakvimi(11, 2026)
işlem2.işlemEkle("2026-11-15", "DMEM besiyeri tazelendi", "Besiyeri ekleme")

#Günlük işlemler ve ikonlar testleri:

print("Günlük işlemler:", işlem2.getGünlükİşlemler("2026-11-15"))
print("Güne ait ikonlar:", işlem2.getGünlükİkonlar("2026-11-15"))

