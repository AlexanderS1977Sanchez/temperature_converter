import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class TemperatureConverterApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Celsius to Fahrenheit Converter")
        self.root.geometry("400x250")
        self.root.resizable(False, False)

        self.create_widgets()

    def create_widgets(self):
        self.title_label = ttk.Label(self.root, text="Temperature Converter", font=("Arial", 16))
        self.title_label.pack(pady=10)

        self.input_frame = ttk.Frame(self.root)
        self.input_frame.pack(pady=10)

        self.celsius_label = ttk.Label(self.input_frame, text="Enter Celsius:")
        self.celsius_label.grid(row=0, column=0, padx=5, pady=5)

        self.celsius_entry = ttk.Entry(self.input_frame, width=20)
        self.celsius_entry.grid(row=0, column=1, padx=5, pady=5)

        self.convert_button = ttk.Button(self.root, text="Convert", command=self.convert_temperature)
        self.convert_button.pack(pady=10)

        self.result_label = ttk.Label(self.root, text="Fahrenheit: ", font=("Arial", 12))
        self.result_label.pack(pady=10)

    def convert_temperature(self):
        try:
            celsius = float(self.celsius_entry.get())
            fahrenheit = (celsius * 9/5) + 32
            self.result_label.config(text=f"Fahrenheit: {fahrenheit:.2f}")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number.")

if __name__ == "__main__":
    root = tk.Tk()
    app = TemperatureConverterApp(root)
    root.mainloop()