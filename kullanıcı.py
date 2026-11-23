#Sabriye İdil Uçarlar 260407002

class Kullanıcı:
   kayıtlı_kullanıcılar=[] 
    def __init__(self,kulllanıcıAdı:str, şifre:str):
        self._kullanıcıAdı:str =kullanıcıAdı
        self._şifre: str=şifre
    def getKullanıcıAdı(self) -> str:
        return self._kullannıcıAdı
@classmethod
    def kayıtOl(cls,kullanıcıAdı:str, şifre:str):
    for üye in cls.kullanıcı:
        if üye.getKullanıcıAdı()==KullanıcıAdı:
            print("Bu kullanıcı adı zaten alınmış, başka bir ad deneyin")
#IK-01: benzersiz bir kullanıcı adı olmalı
        if len(şifre)< 8:
            print(" Şİfre en az 8 karakterli olmaıdır")
            return none
#IK-02: şifre en az 8 karakterli olmalıdır.
    def girişYap(self, kullanıcıAdı: str, şifre: str):
    if self._kullanıcıAdı !=kullanıcıAdı or self._şifre!=şifre:
        print("Kullanıcı Adı veya şifre yanlış")
        return False
    
    def çıkışYap(self):
    self._aktiflik=False
    return True 

   def profilGüncelle(self, kullancıcıAdı:str, şifre:str):
    self._kullanıcıAdı= yeniKullanıcıAdı
    self._şifre= yeniŞifre
    return True

