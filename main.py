"""Entry point for the desktop double-slit simulator."""

import tkinter as tk

from app import ExperimentApp


def main():
    """Create the Tk window and listen for user events."""
    root = tk.Tk()
    ExperimentApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
