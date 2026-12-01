#Sabriye İdil Uçarlar 26041102

class Yönetici:
        def __init__(self, yöneticiAdı: str, şifre: str, yetkiSeviyesi: str):
                self._yöneticiAdı: str = yöneticiAdı
                self._şifre: str = şifre
                self._yetkiSeviyesi: str = yetkiSeviyesi
                self.hücreHattı: list[str] = []
                self.besiyeri: list[str] = []
                self.kimyasallar: list[str] = []
                self._arsiv: list[str] = []
                self._aktiflik = False
                self._onayla = False

        def girişYap(self, yöneticiAdı: str, şifre: str):
                if self._yöneticiAdı == yöneticiAdı and self._şifre == şifre:
                        self._aktiflik = True
                        return True
                print("Hatalı giriş, kullanıcı adı veya şifre hatalı")
                return False

        def çıkışYap(self):
                self._aktiflik = False
                return True

#K-03: Yönetici hesapları onaylar ve girişlerine izin verir
        def hesapOnayla(self, kullanıcı: str):
                if self._onayla:
                        print("Kullanıcı girişine izin verildi")
                        return True
                print("Kullanıcının girişine izin verilmedi")
                return False


#IK-12:Hücre hattı, besiyeri ve kimaysal ekleyip çıkarmayı sadece yönetici yapabilir.
        def hücreHattıGüncelle(self, eskiHücreHattı: str, yeniHücreHattı: str, yönetici: Yönetici):
                if eskiHücreHattı in yönetici.hücreHattı:
                        self.hücreHattı.remove(eskiHücreHattı)
                        self.hücreHattı.append(yeniHücreHattı)
                        return True
                return False

        def besiyeriGüncelle(self, eskiBesiyeri: str, yeniBesiyeri: str, yönetici: Yönetici):
                if eskiBesiyeri in yönetici.besiyeri:
                        self.besiyeri.remove(eskiBesiyeri)
                        self.besiyeri.append(yeniBesiyeri)
                        return True
                return False

        def kimyasallarGüncelle(self, eskiKimyasallar: str, yeniKimyasallar: str, yönetici: Yönetici):
                if eskiKimyasallar in yönetici.kimyasallar:
                        self.kimyasallar.remove(eskiKimyasallar)
                        self.kimyasallar.append(yeniKimyasallar)
                        return True
                return False

        def veriArşivle(self, kayitTipi: str, kaliciSilinsinMi: bool):
                # IK-13: Yönetici tarafından silinen hiçbir veri kalıcı olarak silinmez.
                if kaliciSilinsinMi:
                        print("Veri kalıcı olarak silinmedi, arşive taşındı.")
                        return False

                if kayitTipi in self.hücreHattı:
                        self.hücreHattı.remove(kayitTipi)
                elif kayitTipi in self.besiyeri:
                        self.besiyeri.remove(kayitTipi)
                elif kayitTipi in self.kimyasallar:
                        self.kimyasallar.remove(kayitTipi)

                self._arsiv.append(kayitTipi)
                print(" Veri kalıcı olarak silinmedi, arşive taşındı.")
                return True