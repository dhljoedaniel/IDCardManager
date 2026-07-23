import customtkinter as ctk
from tkinter import filedialog
from core.folder_checker import validate_school_folder


class MainWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("ID Card Management System")
        self.geometry("700x450")

        ctk.CTkLabel(
            self,
            text="School Folder"
        ).pack(pady=10)

        self.folder_entry = ctk.CTkEntry(self, width=500)
        self.folder_entry.pack()

        ctk.CTkButton(
            self,
            text="Browse",
            command=self.browse
        ).pack(pady=10)

        self.result = ctk.CTkTextbox(
            self,
            width=600,
            height=220
        )
        self.result.pack(pady=10)

    def browse(self):

        folder = filedialog.askdirectory()

        if not folder:
            return

        self.folder_entry.delete(0, "end")
        self.folder_entry.insert(0, folder)

        status = validate_school_folder(folder)

        self.result.delete("1.0", "end")

        for key, value in status.items():
            icon = "✅" if value else "❌"
            self.result.insert("end", f"{icon} {key}\n")