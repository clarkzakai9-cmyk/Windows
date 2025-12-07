import tkinter as tk
from tkhtmlview import HTMLLabel

root = tk.Tk()
root.title("My HTML App")
root.geometry("800x600")

# Load external HTML file
with open("desktop.html", "r", encoding="utf-8") as f:
    html_content = f.read()

html_label = HTMLLabel(root, html=html_content)
html_label.pack(fill="both", expand=True)

root.mainloop()
