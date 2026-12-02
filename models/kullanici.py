# Sabriye İdil Uçarlar 260407002


class Kullanıcı:
    kayıtlı_kullanıcılar = []

    def __init__(self, kullanıcıAdı: str, şifre: str):
        self._kullanıcıAdı: str = kullanıcıAdı
        self._şifre: str = şifre
        self._aktiflik = False

    def getKullanıcıAdı(self) -> str:
        return self._kullanıcıAdı

    @classmethod
    def kayıtOl(cls, kullanıcıAdı: str, şifre: str):
        for üye in cls.kayıtlı_kullanıcılar:
            if üye.getKullanıcıAdı() == kullanıcıAdı:
                print("Bu kullanıcı adı zaten alınmış, başka bir ad deneyin")
                return None

        # IK-01: benzersiz bir kullanıcı adı olmalı
        if len(şifre) < 8:
            print("Şifre en az 8 karakterli olmalıdır")
            return None

        # IK-02: şifre en az 8 karakterli olmalıdır.
        yeni_kullanıcı = cls(kullanıcıAdı, şifre)
        cls.kayıtlı_kullanıcılar.append(yeni_kullanıcı)
        return yeni_kullanıcı

    def girişYap(self, kullanıcıAdı: str, şifre: str):
        if self._kullanıcıAdı != kullanıcıAdı or self._şifre != şifre:
            print("Kullanıcı Adı veya şifre yanlış")
            return False

        self._aktiflik = True
        return True

    def çıkışYap(self):
        self._aktiflik = False
        return True

    def profilGüncelle(self, yeniKullanıcıAdı: str, yeniŞifre: str):
        if len(yeniŞifre) < 8:
            print("Şifre en az 8 karakterli olmalıdır")
            return False

        for üye in Kullanıcı.kayıtlı_kullanıcılar:
            if üye is not self and üye.getKullanıcıAdı() == yeniKullanıcıAdı:
                print("Bu kullanıcı adı zaten alınmış, başka bir ad deneyin")
                return False

        self._kullanıcıAdı = yeniKullanıcıAdı
        self._şifre = yeniŞifre
        return True

