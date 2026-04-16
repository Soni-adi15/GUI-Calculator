import tkinter as tk

def click(btn_text):
    if btn_text == "=":
        try:
            result = str(eval(entry.get()))
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except Exception:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif btn_text == "C":
        entry.delete(0, tk.END)

    elif btn_text == "⌫":
        current = entry.get()
        entry.delete(0, tk.END)
        entry.insert(tk.END, current[:-1])

    else:
        entry.insert(tk.END, btn_text)


root = tk.Tk()
root.title("Calculator App")
root.configure(bg="#f6f6f9")

entry = tk.Entry(
    root,
    font=("Arial", 20),
    bg="#f9f9f9",
    fg="#454545",
    borderwidth=4,
    relief="groove",
    justify="right"
)

entry.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="nsew")

buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+'],
    ['C', '⌫']
]

colors = {
    '0': "#A7C7E7", '1': "#A7C7E7", '2': "#A7C7E7", '3': "#A7C7E7",
    '4': "#A7C7E7", '5': "#A7C7E7", '6': "#A7C7E7", '7': "#A7C7E7",
    '8': "#A7C7E7", '9': "#A7C7E7",
    '/': "#FFD6BA", '*': "#FFD6BA", '-': "#FFD6BA", '+': "#FFD6BA",
    '=': "#B8F2E6", '.': "#E0BBE4", 'C': "#FFB7B2", '⌫': "#C7CEEA"
}

for r, row in enumerate(buttons, start=1):
    for c, btn_text in enumerate(row):
        btn_color = colors.get(btn_text, "#f0f0f0")

        btn = tk.Button(
            root,
            text=btn_text,
            font=("Arial", 16, "bold"),
            bg=btn_color,
            fg="#454545",
            width=6,
            height=2,
            activebackground="#ececec",
            command=lambda txt=btn_text: click(txt)
        )

        btn.grid(row=r, column=c, padx=5, pady=5, sticky="nsew")

for i in range(4):
    root.grid_columnconfigure(i, weight=1)

for i in range(6):
    root.grid_rowconfigure(i, weight=1)

root.mainloop()