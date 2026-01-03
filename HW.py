import tkinter as tk

def convert_length():
    try:
        inches = float(entry.get())
        cm = inches * 2.54
        result_label.config(text=f"{cm:.24} cm", fg="blue")
    except ValueError:
        result_label.config(text="Please enter a valid number", fg="red")

window = tk.Tk()
window.title("Length Converter App")
window.geometry("400x400")

instruction_label = tk.Label(window, text="Enter length in Inches:", font=("Arial", 12))
instruction_label.pack(pady=20)

entry = tk.Entry(window, font=("Arial", 12))
entry.pack(pady=10)

convert_button = tk.Button(window, text="Convert to CM", command=convert_length, bg="lightgrey")
convert_button.pack(pady=20)

result_label = tk.Label(window, text="", font=("Arial", 14, "bold"))
result_label.pack(pady=20)

window.mainloop()