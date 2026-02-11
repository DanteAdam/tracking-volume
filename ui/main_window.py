import customtkinter as ctk
from tkinter import filedialog, messagebox
from datetime import datetime
from ui.view_model import ViewModel
from utils.config_manager import ConfigManager


class MainWindow:
    def __init__(self):
        self.config_manager = ConfigManager()
        self.view_model = ViewModel(self.config_manager)
        self.view_model.on_result = self.on_calculation_result
        self.view_model.on_error = self.on_calculation_error
        
        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("blue")
        
        self.root = ctk.CTk()
        self.root.title("Trading Volume Calculator")
        self.root.geometry("500x400")
        
        self.create_widgets()
        self.load_initial_path()

    def create_widgets(self):
        # MT5 Path Selection
        self.path_label = ctk.CTkLabel(self.root, text="MT5 Terminal Path:")
        self.path_label.pack(pady=10)
        
        self.path_entry = ctk.CTkEntry(self.root, width=300)
        self.path_entry.pack()
        
        self.browse_button = ctk.CTkButton(self.root, text="Browse", command=self.browse_mt5_path)
        self.browse_button.pack(pady=5)
        
        # Date Selection
        self.start_date_label = ctk.CTkLabel(self.root, text="Start Date (YYYY-MM-DD):")
        self.start_date_label.pack(pady=10)
        
        self.start_date_entry = ctk.CTkEntry(self.root)
        self.start_date_entry.pack()
        
        self.end_date_label = ctk.CTkLabel(self.root, text="End Date (YYYY-MM-DD):")
        self.end_date_label.pack(pady=10)
        
        self.end_date_entry = ctk.CTkEntry(self.root)
        self.end_date_entry.pack()
        
        # Calculate Button
        self.calculate_button = ctk.CTkButton(self.root, text="Calculate Total Lots", command=self.calculate)
        self.calculate_button.pack(pady=20)
        
        # Result Label
        self.result_label = ctk.CTkLabel(self.root, text="")
        self.result_label.pack(pady=10)

    def load_initial_path(self):
        path = self.view_model.get_mt5_path()
        if path:
            self.path_entry.insert(0, path)

    def browse_mt5_path(self):
        path = filedialog.askopenfilename(title="Select MT5 Terminal", filetypes=[("Executable files", "*.exe")])
        if path:
            self.path_entry.delete(0, ctk.END)
            self.path_entry.insert(0, path)
            self.view_model.set_mt5_path(path)

    def calculate(self):
        try:
            start_date_str = self.start_date_entry.get()
            end_date_str = self.end_date_entry.get()
            
            start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
            end_date = datetime.strptime(end_date_str, "%Y-%m-%d")
            
            self.result_label.configure(text="Calculating...")
            self.view_model.calculate_total_lots_async(start_date, end_date)
        except ValueError:
            messagebox.showerror("Error", "Invalid date format. Use YYYY-MM-DD.")

    def on_calculation_result(self, total_lots: float):
        self.result_label.configure(text=f"Total Lots: {total_lots}")

    def on_calculation_error(self, error: str):
        messagebox.showerror("Error", f"Calculation failed: {error}")
        self.result_label.configure(text="")

    def run(self):
        self.root.mainloop()
