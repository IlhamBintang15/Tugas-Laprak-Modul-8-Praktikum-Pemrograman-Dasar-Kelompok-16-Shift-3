import tkinter as tk 

from tkinter import messagebox 

 

 

WATERMARK = "Kelompok 16 Shift 3" 

KAPASITAS_MAKSIMAL = 10 

 

 

class VibeQueueStack: 

    def __init__(self, root): 

        self.root = root 

        self.root.title(f"Tumpukan Lagu Anak kece abiez - {WATERMARK}") 

        self.root.geometry("460x520") 

        self.root.resizable(False, False) 

        self.root.configure(bg="#FFF4E8") 

 

        self.playlist_stack = [] 

 

        frame_atas = tk.Frame(root, bg="#59434A", pady=12) 

        frame_atas.pack(fill="x") 

 

        tk.Label( 

            frame_atas, 

            text="TUMPUKAN LAGU ANAK KECE ABIEZZ", 

            font=("Arial", 11, "bold"), 

            fg="#FFF4E8", 

            bg="#59434A", 

        ).pack() 

 

        tk.Label( 

            frame_atas, 

            text=WATERMARK, 

            font=("Arial", 10, "bold"), 

            fg="#F7DDE3", 

            bg="#59434A", 

        ).pack(pady=(3, 0)) 

 

        frame_form = tk.Frame(root, bg="#FFF4E8", padx=20, pady=12) 

        frame_form.pack(fill="x") 

 

        tk.Label( 

            frame_form, 

            text="Judul Lagu:", 

            font=("Arial", 10, "bold"), 

            fg="#59434A", 

            bg="#FFF4E8", 

        ).pack(anchor="w") 

 

        self.entry_judul = tk.Entry( 

            frame_form, 

            font=("Arial", 10), 

            width=42, 

            bg="#FFFFFF", 

            fg="#59434A", 

        ) 

        self.entry_judul.pack(pady=(3, 8)) 

 

        tk.Label( 

            frame_form, 

            text="Penyanyi / Artis:", 

            font=("Arial", 10, "bold"), 

            fg="#59434A", 

            bg="#FFF4E8", 

        ).pack(anchor="w") 

 

        self.entry_artis = tk.Entry( 

            frame_form, 

            font=("Arial", 10), 

            width=42, 

            bg="#FFFFFF", 

            fg="#59434A", 

        ) 

        self.entry_artis.pack(pady=(3, 10)) 

 

        frame_tombol = tk.Frame(frame_form, bg="#FFF4E8") 

        frame_tombol.pack(fill="x") 

 

        tk.Button( 

            frame_tombol, 

            text="Tambah Lagu", 

            command=self.push_lagu, 

            font=("Arial", 9, "bold"), 

            bg="#E9A9B8", 

            fg="#59434A", 

            activebackground="#F7DDE3", 

            activeforeground="#59434A", 

            width=13, 

        ).pack(side="left", padx=2) 

 

        tk.Button( 

            frame_tombol, 

            text="Putar Lagu", 

            command=self.pop_lagu, 

            font=("Arial", 9, "bold"), 

            bg="#C96F88", 

            fg="#FFF4E8", 

            activebackground="#E9A9B8", 

            activeforeground="#59434A", 

            width=13, 

        ).pack(side="left", padx=2) 

 

        tk.Button( 

            frame_tombol, 

            text="Lagu Teratas", 

            command=self.peek_lagu, 

            font=("Arial", 9, "bold"), 

            bg="#F7DDE3", 

            fg="#59434A", 

            activebackground="#E9A9B8", 

            activeforeground="#59434A", 

            width=13, 

        ).pack(side="left", padx=2) 

 

        self.label_status = tk.Label( 

            root, 

            text="Lagu Teratas: - | Jumlah: 0/10", 

            font=("Arial", 10, "bold"), 

            fg="#59434A", 

            bg="#F7DDE3", 

            pady=6, 

        ) 

        self.label_status.pack(fill="x", padx=20) 

 

        tk.Label( 

            root, 

            text="Daftar Lagu di Playlist:", 

            font=("Arial", 9, "bold"), 

            fg="#59434A", 

            bg="#FFF4E8", 

        ).pack(anchor="w", padx=20, pady=(10, 4)) 

 

        self.listbox_lagu = tk.Listbox( 

            root, 

            font=("Courier New", 9), 

            width=56, 

            height=11, 

            bg="#FFFFFF", 

            fg="#59434A", 

        ) 

        self.listbox_lagu.pack(padx=20) 

 

        tk.Button( 

            root, 

            text="Kosongkan Playlist", 

            command=self.bersihkan_playlist, 

            font=("Arial", 9, "bold"), 

            bg="#59434A", 

            fg="#FFF4E8", 

            activebackground="#C96F88", 

            activeforeground="#FFF4E8", 

            width=22, 

        ).pack(pady=10) 

 

        tk.Label( 

            root, 

            text=f"{WATERMARK} | Kelompok 16", 

            font=("Arial", 8, "bold"), 

            bg="#E9A9B8", 

            fg="#59434A", 

            pady=5, 

        ).pack(side="bottom", fill="x") 

 

        self.perbarui_tampilan() 

 

    def push_lagu(self): 

        judul = self.entry_judul.get().strip() 

        artis = self.entry_artis.get().strip() 

 

        if len(self.playlist_stack) >= KAPASITAS_MAKSIMAL: 

            messagebox.showwarning( 

                "Playlist Penuh", 

                f"Kapasitas maksimal playlist ({KAPASITAS_MAKSIMAL} lagu) penuh euyy!", 

            ) 

            return 

 

        if judul == "" or artis == "": 

            messagebox.showerror("Error", "Judul lagu dan penyanyi wajib di isi ya boss!") 

            return 

 

        self.playlist_stack.append({"judul": judul, "artis": artis}) 

        self.entry_judul.delete(0, tk.END) 

        self.entry_artis.delete(0, tk.END) 

        self.perbarui_tampilan() 

        messagebox.showinfo("Berhasil", f"'{judul}' - {artis} ditambahkan ke playlist.") 

 

    def pop_lagu(self): 

        if len(self.playlist_stack) == 0: 

            messagebox.showwarning("Playlist Kosong", "Tidak ada lagu yang bisa diputar.") 

            return 

 

        lagu_diputar = self.playlist_stack.pop() 

        self.perbarui_tampilan() 

        messagebox.showinfo( 

            "Memutar Lagu", 

            f"Sedang diputar:\n{lagu_diputar['judul']} - {lagu_diputar['artis']}", 

        ) 

 

    def peek_lagu(self): 

        if len(self.playlist_stack) == 0: 

            messagebox.showinfo("Info", "Playlist masih kosong woy .") 

            return 

 

        lagu_teratas = self.playlist_stack[-1] 

        messagebox.showinfo( 

            "Lagu Teratas", 

            f"Lagu teratas saat ini:\n{lagu_teratas['judul']} - {lagu_teratas['artis']}", 

        ) 

 

    def bersihkan_playlist(self): 

        if len(self.playlist_stack) == 0: 

            return 

        self.playlist_stack.clear() 

        self.perbarui_tampilan() 

 

    def perbarui_tampilan(self): 

        self.listbox_lagu.delete(0, tk.END) 

        jumlah = len(self.playlist_stack) 

 

        if jumlah == 0: 

            self.label_status.config( 

                text=f"Lagu Teratas: - | Jumlah: 0/{KAPASITAS_MAKSIMAL}" 

            ) 

            self.listbox_lagu.insert(tk.END, "(Playlist kosong)") 

            return 

 

        teratas = self.playlist_stack[-1] 

        self.label_status.config( 

            text=f"Lagu Teratas: {teratas['judul']} | Jumlah: {jumlah}/{KAPASITAS_MAKSIMAL}" 

        ) 

 

        nomor = 1 

        for item in reversed(self.playlist_stack): 

            baris = f"{nomor}. {item['judul']} - {item['artis']}" 

            self.listbox_lagu.insert(tk.END, baris) 

            nomor += 1 

 

 

if __name__ == "__main__": 

    root = tk.Tk() 

    app = VibeQueueStack(root) 

    root.mainloop() 