import math
import tkinter as tk
from tkinter import messagebox

def calculate_ex_sum(x, terms=10):
    total_sum = 0
    for n in range(terms):
        term = (x**n) / math.factorial(n)
        total_sum += term
    return total_sum

def berechnen():
    try:
        x_value = float(entry_x.get())
        n_terms = int(entry_terms.get())

        approx = calculate_ex_sum(x_value, n_terms)
        actual = math.exp(x_value)

        result_label.config(
            text=f"Approximation: {approx}\nTatsächlicher Wert: {actual}"
        )

    except ValueError:
        messagebox.showerror("Fehler", "Bitte gültige Zahlen eingeben!")


root = tk.Tk()
root.title("e^x Approximation")
root.geometry("400x250")


tk.Label(root, text="Wert für x:").pack(pady=5)
entry_x = tk.Entry(root)
entry_x.pack()

tk.Label(root, text="Anzahl der Terme:").pack(pady=5)
entry_terms = tk.Entry(root)
entry_terms.pack()

tk.Button(root, text="Berechnen", command=berechnen).pack(pady=10)


result_label = tk.Label(root, text="")
result_label.pack(pady=10)

root.mainloop()
