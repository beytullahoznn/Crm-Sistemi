import tkinter as tk
from tkinter import messagebox, ttk

class Musteri:
    def __init__(self, musteri_id, ad, telefon):
        self.musteri_id = musteri_id
        self.ad = ad
        self.telefon = telefon

    def musteri_ekle(self):
        return f"Müşteri eklendi: {self.ad}"

class Satis:
    def __init__(self, satis_id, urun, fiyat):
        self.satis_id = satis_id
        self.urun = urun
        self.fiyat = fiyat

class DestekTalebi:
    def __init__(self, talep_id, aciklama):
        self.talep_id = talep_id
        self.aciklama = aciklama

# Veri saklama için listeler
musteriler = []
satislar = []
destek_talepleri = []

class CRMApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Basit CRM Sistemi")
        self.root.geometry("600x500")
        self.root.configure(bg="#f0f8ff")

        # Stil
        style = ttk.Style()
        style.configure("TButton", font=("Arial", 10), padding=5)
        style.configure("TLabel", font=("Arial", 10), background="#f0f8ff")
        style.configure("TEntry", font=("Arial", 10))

        # Başlık
        title_label = tk.Label(root, text="Basit CRM Sistemi", font=("Arial", 16, "bold"), bg="#4b9cd3", fg="white", pady=10)
        title_label.pack(fill=tk.X)

        # Notebook için tablar
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

        # Müşteri Tab
        self.musteri_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.musteri_tab, text="Müşteriler")
        self.setup_musteri_tab()

        # Satış Tab
        self.satis_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.satis_tab, text="Satışlar")
        self.setup_satis_tab()

        # Destek Tab
        self.destek_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.destek_tab, text="Destek Talepleri")
        self.setup_destek_tab()

    def setup_musteri_tab(self):
        # Müşteri ekleme
        frame = tk.Frame(self.musteri_tab, bg="#e8f5e8")  # Açık yeşil
        frame.pack(pady=10)

        tk.Label(frame, text="Müşteri ID:", bg="#e8f5e8").grid(row=0, column=0, padx=5, pady=5)
        self.musteri_id_entry = tk.Entry(frame)
        self.musteri_id_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame, text="Ad:", bg="#e8f5e8").grid(row=1, column=0, padx=5, pady=5)
        self.ad_entry = tk.Entry(frame)
        self.ad_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame, text="Telefon:", bg="#e8f5e8").grid(row=2, column=0, padx=5, pady=5)
        self.telefon_entry = tk.Entry(frame)
        self.telefon_entry.grid(row=2, column=1, padx=5, pady=5)

        tk.Button(frame, text="Müşteri Ekle", command=self.musteri_ekle, bg="#32cd32", fg="white").grid(row=3, column=0, columnspan=2, pady=10)

        # Müşteri listesi
        self.musteri_tree = ttk.Treeview(self.musteri_tab, columns=("ID", "Ad", "Telefon"), show="headings")
        self.musteri_tree.heading("ID", text="ID")
        self.musteri_tree.heading("Ad", text="Ad")
        self.musteri_tree.heading("Telefon", text="Telefon")
        self.musteri_tree.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

        tk.Button(self.musteri_tab, text="Listeyi Güncelle", command=self.musterileri_listele, bg="#ffa500", fg="white").pack(pady=5)

    def setup_satis_tab(self):
        # Satış ekleme
        frame = tk.Frame(self.satis_tab, bg="#e0f0ff")  # Açık mavi
        frame.pack(pady=10)

        tk.Label(frame, text="Satış ID:", bg="#e0f0ff").grid(row=0, column=0, padx=5, pady=5)
        self.satis_id_entry = tk.Entry(frame)
        self.satis_id_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame, text="Ürün:", bg="#e0f0ff").grid(row=1, column=0, padx=5, pady=5)
        self.urun_entry = tk.Entry(frame)
        self.urun_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame, text="Fiyat:", bg="#e0f0ff").grid(row=2, column=0, padx=5, pady=5)
        self.fiyat_entry = tk.Entry(frame)
        self.fiyat_entry.grid(row=2, column=1, padx=5, pady=5)

        tk.Button(frame, text="Satış Ekle", command=self.satis_ekle, bg="#1e90ff", fg="white").grid(row=3, column=0, columnspan=2, pady=10)

        # Satış listesi
        self.satis_tree = ttk.Treeview(self.satis_tab, columns=("ID", "Ürün", "Fiyat"), show="headings")
        self.satis_tree.heading("ID", text="ID")
        self.satis_tree.heading("Ürün", text="Ürün")
        self.satis_tree.heading("Fiyat", text="Fiyat")
        self.satis_tree.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

        tk.Button(self.satis_tab, text="Listeyi Güncelle", command=self.satisları_listele, bg="#ffa500", fg="white").pack(pady=5)

    def setup_destek_tab(self):
        # Destek talebi ekleme
        frame = tk.Frame(self.destek_tab, bg="#ffe4e1")  # Açık pembe-kırmızı
        frame.pack(pady=10)

        tk.Label(frame, text="Talep ID:", bg="#ffe4e1").grid(row=0, column=0, padx=5, pady=5)
        self.talep_id_entry = tk.Entry(frame)
        self.talep_id_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame, text="Açıklama:", bg="#ffe4e1").grid(row=1, column=0, padx=5, pady=5)
        self.aciklama_entry = tk.Entry(frame)
        self.aciklama_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Button(frame, text="Destek Talebi Ekle", command=self.destek_talebi_ekle, bg="#dc143c", fg="white").grid(row=2, column=0, columnspan=2, pady=10)

        # Destek listesi
        self.destek_tree = ttk.Treeview(self.destek_tab, columns=("ID", "Açıklama"), show="headings")
        self.destek_tree.heading("ID", text="ID")
        self.destek_tree.heading("Açıklama", text="Açıklama")
        self.destek_tree.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

        tk.Button(self.destek_tab, text="Listeyi Güncelle", command=self.destek_taleplerini_listele, bg="#ffa500", fg="white").pack(pady=5)

    def musteri_ekle(self):
        musteri_id = self.musteri_id_entry.get()
        ad = self.ad_entry.get()
        telefon = self.telefon_entry.get()
        if musteri_id and ad and telefon:
            musteri = Musteri(musteri_id, ad, telefon)
            musteriler.append(musteri)
            messagebox.showinfo("Başarılı", musteri.musteri_ekle())
            self.musteri_id_entry.delete(0, tk.END)
            self.ad_entry.delete(0, tk.END)
            self.telefon_entry.delete(0, tk.END)
            self.musterileri_listele()
        else:
            messagebox.showerror("Hata", "Tüm alanları doldurun!")

    def musterileri_listele(self):
        for row in self.musteri_tree.get_children():
            self.musteri_tree.delete(row)
        for m in musteriler:
            self.musteri_tree.insert("", tk.END, values=(m.musteri_id, m.ad, m.telefon))

    def satis_ekle(self):
        satis_id = self.satis_id_entry.get()
        urun = self.urun_entry.get()
        try:
            fiyat = float(self.fiyat_entry.get())
            satis = Satis(satis_id, urun, fiyat)
            satislar.append(satis)
            messagebox.showinfo("Başarılı", f"Satış eklendi: {urun} - {fiyat} TL")
            self.satis_id_entry.delete(0, tk.END)
            self.urun_entry.delete(0, tk.END)
            self.fiyat_entry.delete(0, tk.END)
            self.satisları_listele()
        except ValueError:
            messagebox.showerror("Hata", "Fiyat sayı olmalı!")

    def satisları_listele(self):
        for row in self.satis_tree.get_children():
            self.satis_tree.delete(row)
        for s in satislar:
            self.satis_tree.insert("", tk.END, values=(s.satis_id, s.urun, f"{s.fiyat} TL"))

    def destek_talebi_ekle(self):
        talep_id = self.talep_id_entry.get()
        aciklama = self.aciklama_entry.get()
        if talep_id and aciklama:
            talep = DestekTalebi(talep_id, aciklama)
            destek_talepleri.append(talep)
            messagebox.showinfo("Başarılı", f"Destek talebi eklendi: {aciklama}")
            self.talep_id_entry.delete(0, tk.END)
            self.aciklama_entry.delete(0, tk.END)
            self.destek_taleplerini_listele()
        else:
            messagebox.showerror("Hata", "Tüm alanları doldurun!")

    def destek_taleplerini_listele(self):
        for row in self.destek_tree.get_children():
            self.destek_tree.delete(row)
        for t in destek_talepleri:
            self.destek_tree.insert("", tk.END, values=(t.talep_id, t.aciklama))

if __name__ == "__main__":
    root = tk.Tk()
    app = CRMApp(root)
    root.mainloop()