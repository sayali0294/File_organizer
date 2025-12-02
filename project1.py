import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

# File categories
categories = {
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov"],
}

def organize_files():
    folder_path = path_var.get()

    if not folder_path:
        messagebox.showerror("Error", "Please select a folder.")
        return

    if not os.path.exists(folder_path):
        messagebox.showerror("Error", "Invalid folder path.")
        return

    try:
        for file in os.listdir(folder_path):
            file_path = os.path.join(folder_path, file)

            # Skip directories
            if os.path.isdir(file_path):
                continue

            _, ext = os.path.splitext(file)
            ext = ext.lower()

            moved = False

            # Move to category folder
            for folder, extensions in categories.items():
                if ext in extensions:
                    category_path = os.path.join(folder_path, folder)
                    os.makedirs(category_path, exist_ok=True)
                    shutil.move(file_path, category_path)
                    moved = True
                    break

            # Move to Others
            if not moved:
                others_path = os.path.join(folder_path, "Others")
                os.makedirs(others_path, exist_ok=True)
                shutil.move(file_path, others_path)

        messagebox.showinfo("Success", "Files organized successfully!")

    except Exception as e:
        messagebox.showerror("Error", f"An error occurred:\n{e}")

def browse_folder():
    folder = filedialog.askdirectory()
    if folder:
        path_var.set(folder)

# ---------------- GUI -----------------
root = tk.Tk()
root.title("File Organizer")
root.geometry("400x200")
root.resizable(False, False)

path_var = tk.StringVar()

tk.Label(root, text="Select Folder to Organize:", font=("Arial", 12)).pack(pady=10)
tk.Entry(root, textvariable=path_var, width=40).pack()
tk.Button(root, text="Browse", command=browse_folder).pack(pady=5)
tk.Button(root, text="Organize Files", command=organize_files, bg="blue", fg="white").pack(pady=10)

root.mainloop()
