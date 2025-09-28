# # # # # # import datetime

# # # # # # # List untuk menyimpan item belanja
# # # # # # items = []

# # # # # # # Fungsi untuk menambahkan item
# # # # # # def tambah_item():
# # # # # #     nama = input("Nama barang: ")
# # # # # #     harga = float(input("Harga satuan (Rp): "))
# # # # # #     jumlah = int(input("Jumlah: "))
# # # # # #     total = harga * jumlah
# # # # # #     items.append({"nama": nama, "harga": harga, "jumlah": jumlah, "total": total})

# # # # # # # Fungsi untuk menampilkan struk
# # # # # # def tampilkan_struk():
# # # # # #     print("\n=== STRUK PEMBELIAN ===")
# # # # # #     print("Tanggal:", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
# # # # # #     print("----------------------------")
# # # # # #     total_bayar = 0
# # # # # #     for item in items:
# # # # # #         print(f"{item['nama']} x{item['jumlah']} = Rp{item['total']:.2f}")
# # # # # #         total_bayar += item['total']
# # # # # #     print("----------------------------")
# # # # # #     print(f"Total Bayar: Rp{total_bayar:.2f}")
# # # # # #     print("============================\n")

# # # # # # # Main program
# # # # # # while True:
# # # # # #     print("=== MENU KASIR ===")
# # # # # #     print("1. Tambah Barang")
# # # # # #     print("2. Tampilkan Struk & Keluar")
# # # # # #     pilihan = input("Pilih menu (1/2): ")

# # # # # #     if pilihan == "1":
# # # # # #         tambah_item()
# # # # # #     elif pilihan == "2":
# # # # # #         tampilkan_struk()
# # # # # #         break
# # # # # #     else:
# # # # # #         print("Pilihan tidak valid. Coba lagi.")
# # # # # import tkinter as tk
# # # # # from tkinter import messagebox

# # # # # items = []

# # # # # def tambah_item():
# # # # #     nama = entry_nama.get()
# # # # #     try:
# # # # #         harga = float(entry_harga.get())
# # # # #         jumlah = int(entry_jumlah.get())
# # # # #     except ValueError:
# # # # #         messagebox.showerror("Input Error", "Harga dan jumlah harus angka.")
# # # # #         return

# # # # #     total = harga * jumlah
# # # # #     items.append((nama, harga, jumlah, total))
    
# # # # #     listbox.insert(tk.END, f"{nama} x{jumlah} = Rp{total:,.2f}")
# # # # #     entry_nama.delete(0, tk.END)
# # # # #     entry_harga.delete(0, tk.END)
# # # # #     entry_jumlah.delete(0, tk.END)

# # # # # def tampilkan_struk():
# # # # #     total_bayar = sum([item[3] for item in items])
# # # # #     struk_text.delete("1.0", tk.END)
# # # # #     struk_text.insert(tk.END, "======= STRUK PEMBELIAN =======\n")
# # # # #     for item in items:
# # # # #         struk_text.insert(tk.END, f"{item[0]} x{item[2]} = Rp{item[3]:,.2f}\n")
# # # # #     struk_text.insert(tk.END, "------------------------------\n")
# # # # #     struk_text.insert(tk.END, f"Total Bayar: Rp{total_bayar:,.2f}\n")
# # # # #     struk_text.insert(tk.END, "==============================\n")

# # # # # # Setup GUI
# # # # # root = tk.Tk()
# # # # # root.title("Program Kasir Sederhana")

# # # # # # Input Form
# # # # # tk.Label(root, text="Nama Barang").grid(row=0, column=0)
# # # # # tk.Label(root, text="Harga").grid(row=1, column=0)
# # # # # tk.Label(root, text="Jumlah").grid(row=2, column=0)

# # # # # entry_nama = tk.Entry(root)
# # # # # entry_nama.grid(row=0, column=1)

# # # # # entry_harga = tk.Entry(root)
# # # # # entry_harga.grid(row=1, column=1)

# # # # # entry_jumlah = tk.Entry(root)
# # # # # entry_jumlah.grid(row=2, column=1)

# # # # # tk.Button(root, text="Tambah", command=tambah_item).grid(row=3, column=0, columnspan=2, pady=5)

# # # # # # Listbox dan tombol struk
# # # # # listbox = tk.Listbox(root, width=40)
# # # # # listbox.grid(row=4, column=0, columnspan=2)

# # # # # tk.Button(root, text="Tampilkan Struk", command=tampilkan_struk).grid(row=5, column=0, columnspan=2, pady=5)

# # # # # # Area Struk
# # # # # struk_text = tk.Text(root, height=10, width=40)
# # # # # struk_text.grid(row=6, column=0, columnspan=2, pady=5)

# # # # # root.mainloop()
# # # # import tkinter as tk
# # # # from tkinter import messagebox

# # # # items = []

# # # # def tambah_item():
# # # #     nama = entry_nama.get()
# # # #     try:
# # # #         harga = float(entry_harga.get())
# # # #         jumlah = int(entry_jumlah.get())
# # # #     except ValueError:
# # # #         messagebox.showerror("Input Error", "Harga dan jumlah harus angka.")
# # # #         return

# # # #     total = harga * jumlah
# # # #     items.append((nama, harga, jumlah, total))
    
# # # #     listbox.insert(tk.END, f"{nama} x{jumlah} = Rp{total:,.2f}")
# # # #     entry_nama.delete(0, tk.END)
# # # #     entry_harga.delete(0, tk.END)
# # # #     entry_jumlah.delete(0, tk.END)

# # # # def tampilkan_struk():
# # # #     total_bayar = sum([item[3] for item in items])
# # # #     struk_text.delete("1.0", tk.END)
# # # #     struk_text.insert(tk.END, "======= STRUK PEMBELIAN =======\n")
# # # #     for item in items:
# # # #         struk_text.insert(tk.END, f"{item[0]} x{item[2]} = Rp{item[3]:,.2f}\n")
# # # #     struk_text.insert(tk.END, "------------------------------\n")
# # # #     struk_text.insert(tk.END, f"Total Bayar: Rp{total_bayar:,.2f}\n")
# # # #     struk_text.insert(tk.END, "==============================\n")

# # # # # Setup GUI
# # # # root = tk.Tk()
# # # # root.title("Program Kasir Sederhana")

# # # # # Input Form
# # # # tk.Label(root, text="Nama Barang").grid(row=0, column=0)
# # # # tk.Label(root, text="Harga").grid(row=1, column=0)
# # # # tk.Label(root, text="Jumlah").grid(row=2, column=0)

# # # # entry_nama = tk.Entry(root)
# # # # entry_nama.grid(row=0, column=1)

# # # # entry_harga = tk.Entry(root)
# # # # entry_harga.grid(row=1, column=1)

# # # # entry_jumlah = tk.Entry(root)
# # # # entry_jumlah.grid(row=2, column=1)

# # # # tk.Button(root, text="Tambah", command=tambah_item).grid(row=3, column=0, columnspan=2, pady=5)

# # # # # Listbox dan tombol struk
# # # # listbox = tk.Listbox(root, width=40)
# # # # listbox.grid(row=4, column=0, columnspan=2)

# # # # tk.Button(root, text="Tampilkan Struk", command=tampilkan_struk).grid(row=5, column=0, columnspan=2, pady=5)

# # # # # Area Struk
# # # # struk_text = tk.Text(root, height=10, width=40)
# # # # struk_text.grid(row=6, column=0, columnspan=2, pady=5)

# # # # root.mainloop()
# # # import tkinter as tk
# # # import random

# # # # Ukuran grid
# # # WIDTH = 400
# # # HEIGHT = 400
# # # GRID_SIZE = 20

# # # # Setup awal
# # # root = tk.Tk()
# # # root.title("Snake Game")

# # # canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
# # # canvas.pack()

# # # # Arah awal: kanan
# # # direction = "Right"

# # # # Buat ular (list koordinat)
# # # snake = [(100, 100), (80, 100), (60, 100)]
# # # snake_squares = []

# # # # Buat makanan
# # # food = None

# # # # Fungsi buat kotak ular
# # # def draw_snake():
# # #     global snake_squares
# # #     for square in snake_squares:
# # #         canvas.delete(square)
# # #     snake_squares = []
# # #     for x, y in snake:
# # #         square = canvas.create_rectangle(x, y, x + GRID_SIZE, y + GRID_SIZE, fill="green")
# # #         snake_squares.append(square)

# # # # Fungsi buat makanan
# # # def create_food():
# # #     global food
# # #     if food:
# # #         canvas.delete(food)
# # #     while True:
# # #         x = random.randint(0, (WIDTH - GRID_SIZE) // GRID_SIZE) * GRID_SIZE
# # #         y = random.randint(0, (HEIGHT - GRID_SIZE) // GRID_SIZE) * GRID_SIZE
# # #         if (x, y) not in snake:
# # #             break
# # #     food = canvas.create_oval(x, y, x + GRID_SIZE, y + GRID_SIZE, fill="red")
# # #     return x, y

# # # food_position = create_food()

# # # # Fungsi gerak
# # # def move():
# # #     global food_position
# # #     x, y = snake[0]

# # #     if direction == "Up":
# # #         y -= GRID_SIZE
# # #     elif direction == "Down":
# # #         y += GRID_SIZE
# # #     elif direction == "Left":
# # #         x -= GRID_SIZE
# # #     elif direction == "Right":
# # #         x += GRID_SIZE

# # #     new_head = (x, y)

# # #     # Cek tabrak tembok atau badan sendiri
# # #     if (
# # #         x < 0 or x >= WIDTH or
# # #         y < 0 or y >= HEIGHT or
# # #         new_head in snake
# # #     ):
# # #         canvas.create_text(WIDTH // 2, HEIGHT // 2, text="GAME OVER", fill="white", font=("Arial", 24))
# # #         return

# # #     snake.insert(0, new_head)

# # #     # Makan atau tidak
# # #     if new_head == food_position:
# # #         food_position = create_food()
# # #     else:
# # #         snake.pop()

# # #     draw_snake()
# # #     root.after(100, move)

# # # # Fungsi ganti arah
# # # def change_direction(event):
# # #     global direction
# # #     new_dir = event.keysym
# # #     opposites = {"Up":"Down", "Down":"Up", "Left":"Right", "Right":"Left"}
# # #     if new_dir in ["Up", "Down", "Left", "Right"]:
# # #         if new_dir != opposites.get(direction):  # tidak boleh langsung balik arah
# # #             direction = new_dir

# # # # Key binding
# # # root.bind("<Key>", change_direction)

# # # # Start game
# # # draw_snake()
# # # move()

# # # root.mainloop()
# # def print_board(board):
# #     print("\nPapan:")
# #     for row in board:
# #         print(" | ".join(cell if cell else " " for cell in row))
# #         print("-" * 9)

# # def is_valid_move(board, row, col):
# #     return 0 <= row < 3 and 0 <= col < 3 and board[row][col] == ""

# # def check_sos(board, row, col):
# #     directions = [
# #         (0, 1),   # horizontal
# #         (1, 0),   # vertical
# #         (1, 1),   # diagonal \
# #         (1, -1),  # diagonal /
# #     ]
# #     count = 0
# #     for dr, dc in directions:
# #         # Check for pattern S-O-S centered at board[row][col]
# #         for offset in [-1, 0]:  # check both forward and backward directions
# #             try:
# #                 r1, c1 = row + offset * dr, col + offset * dc
# #                 r2, c2 = row, col
# #                 r3, c3 = row - offset * dr, col - offset * dc

# #                 if all(0 <= r < 3 and 0 <= c < 3 for r, c in [(r1, c1), (r2, c2), (r3, c3)]):
# #                     if board[r1][c1] == "S" and board[r2][c2] == "O" and board[r3][c3] == "S":
# #                         count += 1
# #             except:
# #                 continue
# #     return count

# # def is_board_full(board):
# #     return all(all(cell != "" for cell in row) for row in board)

# # def main():
# #     board = [["" for _ in range(3)] for _ in range(3)]
# #     scores = [0, 0]
# #     players = ["Pemain 1", "Pemain 2"]
# #     current_player = 0

# #     while not is_board_full(board):
# #         print_board(board)
# #         print(f"{players[current_player]}'s giliran. Skor: {scores[0]} - {scores[1]}")
# #         huruf = input("Masukkan huruf (S/O): ").upper()
# #         if huruf not in ["S", "O"]:
# #             print("Masukkan hanya S atau O!")
# #             continue

# #         try:
# #             row = int(input("Masukkan baris (0-2): "))
# #             col = int(input("Masukkan kolom (0-2): "))
# #         except ValueError:
# #             print("Masukkan angka yang valid!")
# #             continue

# #         if not is_valid_move(board, row, col):
# #             print("Posisi tidak valid atau sudah terisi!")
# #             continue

# #         board[row][col] = huruf
# #         points = check_sos(board, row, col)
# #         if points > 0:
# #             print(f"{players[current_player]} mendapatkan {points} poin!")
# #             scores[current_player] += points
# #             # Pemain dapat giliran lagi jika mendapat poin
# #         else:
# #             current_player = 1 - current_player  # tukar pemain

# #     print_board(board)
# #     print("\nPermainan selesai!")
# #     print(f"Skor akhir: {players[0]}: {scores[0]} | {players[1]}: {scores[1]}")
# #     if scores[0] > scores[1]:
# #         print("Pemenangnya adalah Pemain 1!")
# #     elif scores[1] > scores[0]:
# #         print("Pemenangnya adalah Pemain 2!")
# #     else:
# #         print("Permainan seri!")

# # if __name__ == "__main__":
# #     main()

# import tkinter as tk
# from tkinter import ttk, messagebox, filedialog
# import openpyxl
# from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
# from reportlab.lib.pagesizes import A4
# from reportlab.lib import colors
# from reportlab.lib.styles import getSampleStyleSheet

# # === SETUP WINDOW ===
# root = tk.Tk()
# root.title("Pendaftaran Pasien")
# root.geometry("800x550")

# # === FORM ENTRY ===
# fields = ['Nama', 'Umur', 'Jenis Kelamin', 'Alamat', 'Keluhan']
# entries = {}

# for i, field in enumerate(fields):
#     lbl = tk.Label(root, text=field)
#     lbl.grid(row=i, column=0, padx=10, pady=5, sticky='w')
    
#     if field == 'Jenis Kelamin':
#         cb = ttk.Combobox(root, values=['Laki-laki', 'Perempuan'], width=37)
#         cb.grid(row=i, column=1, padx=10, pady=5)
#         entries[field] = cb
#     else:
#         ent = tk.Entry(root, width=40)
#         ent.grid(row=i, column=1, padx=10, pady=5)
#         entries[field] = ent

# # === TABEL PASIEN ===
# tree = ttk.Treeview(root, columns=fields, show='headings')
# for col in fields:
#     tree.heading(col, text=col)
#     tree.column(col, width=130)
# tree.grid(row=6, column=0, columnspan=3, padx=10, pady=10)

# # === PENYIMPANAN DATA ===
# data_pasien = []

# # === FUNGSI ===
# def tambah_data():
#     data = [entries[f].get() for f in fields]
#     if '' in data:
#         messagebox.showwarning("Peringatan", "Semua data harus diisi!")
#         return
#     tree.insert('', 'end', values=data)
#     data_pasien.append(data)
#     for f in fields:
#         entries[f].delete(0, tk.END)

# def export_excel():
#     file_path = filedialog.asksaveasfilename(defaultextension='.xlsx', filetypes=[("Excel files", "*.xlsx")])
#     if not file_path:
#         return
#     wb = openpyxl.Workbook()
#     ws = wb.active
#     ws.append(fields)
#     for row in data_pasien:
#         ws.append(row)
#     wb.save(file_path)
#     messagebox.showinfo("Sukses", f"Data berhasil disimpan ke Excel:\n{file_path}")

# def export_pdf():
#     file_path = filedialog.asksaveasfilename(defaultextension='.pdf', filetypes=[("PDF files", "*.pdf")])
#     if not file_path:
#         return
#     pdf = SimpleDocTemplate(file_path, pagesize=A4)
#     style = getSampleStyleSheet()
#     elements = [Paragraph("Data Pendaftaran Pasien", style['Title']), Paragraph(" ")]
    
#     table_data = [fields] + data_pasien
#     t = Table(table_data, repeatRows=1)
#     t.setStyle(TableStyle([
#         ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
#         ('GRID', (0, 0), (-1, -1), 1, colors.black),
#         ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
#         ('VALIGN', (0, 0), (-1, -1), 'TOP'),
#     ]))
#     elements.append(t)
#     pdf.build(elements)
#     messagebox.showinfo("Sukses", f"Data berhasil disimpan ke PDF:\n{file_path}")

# # === BUTTONS ===
# btn_tambah = tk.Button(root, text="Tambah", command=tambah_data, width=20)
# btn_tambah.grid(row=5, column=0, padx=10, pady=10)

# btn_excel = tk.Button(root, text="Export ke Excel", command=export_excel, width=20)
# btn_excel.grid(row=5, column=1, padx=10, pady=10)

# btn_pdf = tk.Button(root, text="Export ke PDF", command=export_pdf, width=20)
# btn_pdf.grid(row=5, column=2, padx=10, pady=10)
# root.mainloop()
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import openpyxl
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

# === SETUP WINDOW ===
root = tk.Tk()
root.title("Pendaftaran Pasien")
root.geometry("800x550")

# === FORM ENTRY ===
fields = ['Nama', 'Umur', 'Jenis Kelamin', 'Alamat', 'Keluhan']
entries = {}

for i, field in enumerate(fields):
    lbl = tk.Label(root, text=field)
    lbl.grid(row=i, column=0, padx=10, pady=5, sticky='w')
    
    if field == 'Jenis Kelamin':
        cb = ttk.Combobox(root, values=['Laki-laki', 'Perempuan'], width=37)
        cb.grid(row=i, column=1, padx=10, pady=5)
        entries[field] = cb
    else:
        ent = tk.Entry(root, width=40)
        ent.grid(row=i, column=1, padx=10, pady=5)
        entries[field] = ent

# === TABEL PASIEN ===
tree = ttk.Treeview(root, columns=fields, show='headings')
for col in fields:
    tree.heading(col, text=col)
    tree.column(col, width=130)
tree.grid(row=6, column=0, columnspan=3, padx=10, pady=10)

# === PENYIMPANAN DATA ===
data_pasien = []

# === FUNGSI ===
def tambah_data():
    data = [entries[f].get() for f in fields]
    if '' in data:
        messagebox.showwarning("Peringatan", "Semua data harus diisi!")
        return
    tree.insert('', 'end', values=data)
    data_pasien.append(data)
    for f in fields:
        entries[f].delete(0, tk.END)

def export_excel():
    file_path = filedialog.asksaveasfilename(defaultextension='.xlsx', filetypes=[("Excel files", "*.xlsx")])
    if not file_path:
        return
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(fields)
    for row in data_pasien:
        ws.append(row)
    wb.save(file_path)
    messagebox.showinfo("Sukses", f"Data berhasil disimpan ke Excel:\n{file_path}")

def export_pdf():
    file_path = filedialog.asksaveasfilename(defaultextension='.pdf', filetypes=[("PDF files", "*.pdf")])
    if not file_path:
        return
    pdf = SimpleDocTemplate(file_path, pagesize=A4)
    style = getSampleStyleSheet()
    elements = [Paragraph("Data Pendaftaran Pasien", style['Title']), Paragraph(" ")]
    
    table_data = [fields] + data_pasien
    t = Table(table_data, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    elements.append(t)
    pdf.build(elements)
    messagebox.showinfo("Sukses", f"Data berhasil disimpan ke PDF:\n{file_path}")

# === BUTTONS ===
btn_tambah = tk.Button(root, text="Tambah", command=tambah_data, width=20)
btn_tambah.grid(row=5, column=0, padx=10, pady=10)

btn_excel = tk.Button(root, text="Export ke Excel", command=export_excel, width=20)
btn_excel.grid(row=5, column=1, padx=10, pady=10)

btn_pdf = tk.Button(root, text="Export ke PDF", command=export_pdf, width=20)
btn_pdf.grid(row=5, column=2, padx=10, pady=10)

root.mainloop()