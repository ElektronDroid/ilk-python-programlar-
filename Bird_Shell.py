import customtkinter as ctk
import subprocess as su
class Bird:
    def __init__(self):
        self.pencere=ctk.CTk()
        self.pencere.geometry("500x500")
        self.pencere.title("Bird Shell")
        self.Sonuçlar="Bekle az"
        ctk.set_appearance_mode("Dark")
        self.arayüz()
    def arayüz(self):
        self.Karşılama=ctk.CTkLabel(self.pencere,text="Yerli Shellimiz Bird Shelle Hoş Geldiniz")
        self.Karşılama.place(x=150,y=50)
        self.Giriş=ctk.CTkEntry(self.pencere,placeholder_text="Komut yaz")
        self.Giriş.place(x=170,y=150)
        self.düğme=ctk.CTkButton(self.pencere,text="Komutu gönder",command=self.terminal)
        self.düğme.place(x=170,y=200) 
        self.gösterge=ctk.CTkLabel(self.pencere,text=self.Sonuçlar)
        self.gösterge.place(x=210,y=300)
    def terminal(self):
        try:
            self.komut=self.Giriş.get().split()
            self.termina=su.run(self.komut,shell=False,capture_output=True,text=True)
            self.gösterge.configure(text=self.termina.stdout)
        except Exception as e:
            self.gösterge.configure(text=str(e))
            pass
if __name__=="__main__":
    kuş=Bird()
    kuş.pencere.mainloop()
    

        
        