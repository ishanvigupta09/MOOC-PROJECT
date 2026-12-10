import tkinter as tk
from gui import ExpenseTrackerGUI
from storage import initialize_storage


def main():

    initialize_storage()

    root = tk.Tk()

    app = ExpenseTrackerGUI(root)

    root.mainloop()


if __name__ == "__main__":
    main()