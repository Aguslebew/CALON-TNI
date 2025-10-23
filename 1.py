import customtkinter as ctk
from tkinter import messagebox
import json, os, re

CONFIG_FILE = 'config.json'

#--- Fungsi bantu ---
def validasi_email(email):
    return re.match(r'^[\w\.-]+[\w\.-]+\.\w+$',email) is not None

def simpan_config(email='', remember=False):
    with open(CONFIG_FILE, 'w') as f:
        json.dump({'email': email, 'remember': remember}, f)

def load_config():
    if os.path.exists(CONFIG_FILE):
        with open (CONFIG_FILE, 'r') as f:
            try: return json.load(f)
            except: pass
    return {'email': '', "remember": False}

# --- Fungsi tombol ---
def login():
    email, password, remember = entry_email.get(),entry_password.get(), var_remember.get()
    if not email or not password:
        return messagebox.showwarning('peringatan', 'email dan kata sandi harus diisi!')
    if not validasi_email(email):
        return messagebox.showerror('error', 'format email tidak valid!')
    simpan_config(email if remember else '', remember)
    messagebox.showinfo('login', f'login berhasil!\nEmail: {email}\nIngat saya: {Remember}')

def logout():
    simpan_config()
    entry_email.delete(0, 'end')
    entry_password.delete(0, 'end')
    var_remember.set(False)
    messagebox.showinfo('logout', 'Anda berhasil logout.')
def toggle_password():
    if entry_password.cget('show') == '':
        entry_password.configure(show='*');
        btn_toggle.configure(text='open')
    else:
        entry_password.configure(show='');
        btn_toggle.configure(text='close')

#---GUI---
ctk.set_appearance_mode('light')
ctk.set_default_color_theme('green')

app = ctk.CTk()
app.title('login app')
app.geometry('400x400')

ctk.CTkLabel(app, text='login ke aplikasi',font=('Arial', 16, 'bold')).pack(pady=10)

entry_email = ctk.CTkEntry(app,placeholder_text='masukkan email', show='', width=230)
entry_email.pack(pady=10)

frame_pw = ctk.CTkFrame(app, fg_color='transparent')
frame_pw.pack(pady=5)

entry_password = ctk.CTkEntry(frame_pw,placeholder_text='kata sandi', show='*', width=230)
entry_password.pack(side='left' , padx=5)

btn_toggle = ctk.CTkButton(frame_pw, text='close',width=40, command=toggle_password)
btn_toggle.pack(side='left')

var_remember = ctk.BooleanVar()
ctk.CTkCheckBox(app, text='ingat saya', variable=var_remember).pack(pady=5)

ctk.CTkButton(app, text='masuk',width=200,command=login).pack(pady=5)
ctk.CTkButton(app, text='logout', width=200,fg_color='red', command=logout).pack(pady=5)

# Load config saat aplikasi dibuka
config = load_config()
if config['remember']:
    entry_email.insert(0, config['email'])
    var_remember.set(True)

app.mainloop()

        
