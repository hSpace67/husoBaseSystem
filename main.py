import tkinter as tk
from tkinter import messagebox
import cv2
from PIL import Image, ImageTk

class SavunmaSistemi:
    def __init__(self, root):
        self.root = root
        self.root.title("Çelikkubbe Kontrol Merkezi")
        self.root.geometry("500x400")
        self.root.configure(bg="#0f172a")
        
        self.dogru_sifre = "123456"
        self.cap = None # Kamera nesnesi başlangıçta boş

        # --- GİRİŞ EKRANI ---
        self.giris_frame = tk.Frame(self.root, bg="#0f172a")
        self.giris_frame.pack(expand=True)

        tk.Label(self.giris_frame, text="GÜVENLİ ERİŞİM", font=("Arial", 18, "bold"), fg="#38bdf8", bg="#0f172a").pack(pady=20)
        
        self.ent_sifre = tk.Entry(self.giris_frame, show="●", font=("Arial", 14), width=15, justify='center')
        self.ent_sifre.pack(pady=10)
        self.ent_sifre.focus_set()

        tk.Button(self.giris_frame, text="SİSTEME BAĞLAN", command=self.sifre_kontrol, bg="#38bdf8", fg="black", font=("Arial", 10, "bold")).pack(pady=20)

        self.root.bind('<Return>', lambda e: self.sifre_kontrol())

    def sifre_kontrol(self):
        if self.ent_sifre.get() == self.dogru_sifre:
            self.giris_frame.destroy()
            self.ana_paneli_kur()
        else:
            messagebox.showerror("Hata", "Geçersiz Şifre!")

    def ana_paneli_kur(self):
        self.root.geometry("1100x700") # Panel için ekranı büyüt
        
        # Üst Başlık Çubuğu
        header = tk.Frame(self.root, bg="#1e293b", height=60)
        header.pack(side="top", fill="x")
        tk.Label(header, text="ÇELİKKUBBE HAVA SAVUNMA SİSTEMİ - ANA PANEL", font=("Arial", 14, "bold"), fg="white", bg="#1e293b").pack(pady=15, padx=20, side="left")

        # Sol Menü (Modüller)
        sidebar = tk.Frame(self.root, bg="#0f172a", width=250)
        sidebar.pack(side="left", fill="y", padx=20, pady=20)
        
        moduller = ["Radar Verileri", "Hedef Takibi", "Mühimmat Durumu", "Sistem Günlüğü"]
        for mod in moduller:
            tk.Button(sidebar, text=mod, font=("Arial", 11), bg="#1e293b", fg="white", width=20, pady=10, bd=0).pack(pady=5)

        # --- SAĞ ÜST KÖŞE: KAMERA EKRANI ---
        self.kamera_cerceve = tk.LabelFrame(self.root, text=" CANLI YAYIN / GÖZLEM ", fg="#38bdf8", bg="#0f172a", font=("Arial", 10, "bold"))
        self.kamera_cerceve.place(x=750, y=80, width=320, height=240)

        self.video_etiketi = tk.Label(self.kamera_cerceve, bg="black")
        self.video_etiketi.pack(expand=True, fill="both")

        # Kamerayı başlat
        self.cap = cv2.VideoCapture(0)
        self.kamera_guncelle()

        # Alt Bilgi Ekranı (Durum Mesajları)
        self.log_alani = tk.Label(self.root, text="[SİSTEM]: Tüm birimler aktif hale getirildi.", fg="#22c55e", bg="#0f172a", font=("Courier", 10))
        self.log_alani.pack(side="bottom", anchor="w", padx=20, pady=10)

    def kamera_guncelle(self):
        if self.cap:
            ret, frame = self.cap.read()
            if ret:
                # Görüntüyü sağ köşeye sığacak şekilde boyutlandır (320x240)
                frame = cv2.resize(frame, (310, 220))
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                
                # Tkinter uyumlu formata çevir
                img = Image.fromarray(frame)
                imgtk = ImageTk.PhotoImage(image=img)
                
                self.video_etiketi.imgtk = imgtk
                self.video_etiketi.configure(image=imgtk)
            
            # Her 10 milisaniyede bir kendini tazele
            self.root.after(10, self.kamera_guncelle)

if __name__ == "__main__":
    root = tk.Tk()
    app = SavunmaSistemi(root)
    root.mainloop()