
        import requests as req
import tkinter as tk
import threading as th
class Kontrol:
    def __init__(self):
        self.pencere=tk.Tk()
        self.pencere.geometry("500x500")
        self.durum="Bekleniyor"
        self.hata="Hatalar burada gözükür"
        self.arayüz()
    def arayüz(self):
        self.etiket=tk.Label(self.pencere,text=self.durum)
        self.etiket.pack()
        self.giriş=tk.Entry(self.pencere)
        self.giriş.pack()
        self.giris_dugme=tk.Button(self.pencere,text="istek at",command=self.işçi)
        self.giris_dugme.pack()
        self.hata_durum=tk.Label(self.pencere,text=self.hata)
        self.hata_durum.pack()
        self.klavuz=tk.Label(self.pencere,text="Dönüş kodlarının karşılıkları: 404:site yok 403:banlanmışsın ,200:başarılı")
        self.klavuz.pack()
    def motor(self):
        try:
            self.adres=self.giriş.get().strip()
            self.istek=f"https://{self.adres}"
            self.istek_at=req.get(self.istek,timeout=4,allow_redirects=False)
            self.kod=self.istek_at.status_code
            if self.kod==200:
                self.durum=f"İstek başarılı kod: {self.kod}"
                self.configler()
            elif self.kod==403:
                self.durum=f"yasaklanmışsın {self.kod}"
                self.configler()
            elif self.kod==404:
                self.durum=f"siteye bağlanamadık: {self.kod}"
                self.configler()
            else:
                self.durum=f"sitenin döndürdüğü kod: {self.kod}"
                self.configler()
        except Exception as c:
            self.hata=c
            self.hata_durum.config(text=c)
            self.configler()
    def configler(self):
        self.etiket.config(text=self.durum)
    def işçi(self):
        self.iş=th.Thread(target=self.motor)
        self.iş.start()
if __name__=="__main__":
    kontrolcü=Kontrol()
    kontrolcü.pencere.mainloop()
            
