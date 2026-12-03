"""
main.py
Titik masuk program Clinimals.
Jalankan dengan:  python main.py
"""
import tkinter as tk

from gui import ClinimalsApp


def main():
    root = tk.Tk()
    ClinimalsApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
