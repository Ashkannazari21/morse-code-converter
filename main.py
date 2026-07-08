import tkinter as tk
from converter import text_to_morse

def convert():
    text = input_text.get("1.0", tk.END).strip()
    morse = text_to_morse(text)

    # Enable output box
    output_text.config(state="normal")

    # Update output
    output_text.delete("1.0", tk.END)
    output_text.insert("1.0", morse)

    # Disable output box again
    output_text.config(state="disabled")


window = tk.Tk()
window.title("Morse Converter")

WINDOW_WIDTH = 700
WINDOW_HEIGHT = 400
X_PAD = 10
Y_PAD = 10
FONT = ("Arial", 11, "bold")

window.geometry(f'{WINDOW_WIDTH}x{WINDOW_HEIGHT}')
window.resizable(False, False)

text_label = tk.Label(window, text="Plain Text", font=FONT)
text_label.grid(column=0, row=0, padx=X_PAD, pady=Y_PAD)

morse_label = tk.Label(window, text="Morse Code",
                       font=FONT)
morse_label.grid(column=2, row=0, padx=X_PAD, pady=Y_PAD)

input_text = tk.Text(window, width=30, height=15, padx=8, pady=8)
input_text.grid(column=0, row=1, padx=X_PAD, pady=Y_PAD)


output_text = tk.Text(window, width=30,
                      height=15,
                      padx=8, pady=8,
                      state="disabled")
output_text.grid(column=2, row=1, padx=X_PAD, pady=Y_PAD)


convert_button = tk.Button(window,
                           text="Convert →",
                           command=convert,
                           width=12,
                           height=2,
                           font=FONT)
convert_button.grid(column=1, row=1, padx=15)

window.grid_columnconfigure(0, weight=1)
window.grid_columnconfigure(1, weight=0)
window.grid_columnconfigure(2, weight=1)

window.mainloop()