"""Componentes visuais reutilizáveis: card, campo de texto, combobox e botão."""

import tkinter as tk
from tkinter import ttk

from .tema import (
    COR_BORDER,
    COR_BTN_PRIMARY,
    COR_BTN_PRIMARY_HOVER,
    COR_BTN_SECONDARY,
    COR_BTN_SECONDARY_HOVER,
    COR_BTN_SUCCESS,
    COR_BTN_SUCCESS_HOVER,
    COR_CARD,
    COR_HEADER_LIGHT,
    COR_TEXT_DARK,
)


class ModernCard(tk.Frame):
    def __init__(self, parent, title=None, **kwargs):
        super().__init__(parent, bg=COR_CARD, bd=0, **kwargs)

        border_frame = tk.Frame(self, bg=COR_BORDER, bd=1, relief="flat")
        border_frame.pack(fill="both", expand=True, padx=2, pady=2)

        content = tk.Frame(border_frame, bg=COR_CARD)
        content.pack(fill="both", expand=True, padx=1, pady=1)

        if title:
            title_frame = tk.Frame(content, bg=COR_HEADER_LIGHT, height=40)
            title_frame.pack(fill="x")
            title_frame.pack_propagate(False)

            tk.Label(
                title_frame,
                text=title,
                font=("Segoe UI", 11, "bold"),
                fg="white",
                bg=COR_HEADER_LIGHT
            ).pack(side="left", padx=15, pady=10)

        self.content_frame = tk.Frame(content, bg=COR_CARD)
        self.content_frame.pack(fill="both", expand=True, padx=15, pady=15)


class StyledEntry(tk.Frame):
    def __init__(self, parent, label_text, width=150, **kwargs):
        super().__init__(parent, bg=COR_CARD)

        tk.Label(
            self,
            text=label_text,
            font=("Segoe UI", 9, "bold"),
            bg=COR_CARD,
            fg=COR_TEXT_DARK
        ).pack(anchor="w", pady=(0, 5))

        entry_frame = tk.Frame(self, bg=COR_BORDER, bd=1)
        entry_frame.pack(fill="x")

        self.entry = tk.Entry(
            entry_frame,
            font=("Segoe UI", 10),
            bg="white",
            fg=COR_TEXT_DARK,
            relief="flat",
            bd=5
        )
        self.entry.pack(fill="both", expand=True)

    def get(self):
        return self.entry.get()

    def delete(self, first, last):
        self.entry.delete(first, last)

    def insert(self, index, string):
        self.entry.insert(index, string)


class StyledCombobox(tk.Frame):
    def __init__(self, parent, label_text, values, width=18, **kwargs):
        super().__init__(parent, bg=COR_CARD)

        tk.Label(
            self,
            text=label_text,
            font=("Segoe UI", 9, "bold"),
            bg=COR_CARD,
            fg=COR_TEXT_DARK
        ).pack(anchor="w", pady=(0, 5))

        self.combo = ttk.Combobox(
            self,
            values=values,
            width=width,
            font=("Segoe UI", 10),
            state="readonly"
        )
        self.combo.pack(fill="x")

    def get(self):
        return self.combo.get()

    def set(self, value):
        self.combo.set(value)

    def current(self, index):
        self.combo.current(index)

    def bind(self, event, handler):
        self.combo.bind(event, handler)


class ModernButton(tk.Button):
    def __init__(self, master, text, command, btn_type="primary", icon="", **kwargs):
        colors = {
            "primary": (COR_BTN_PRIMARY, COR_BTN_PRIMARY_HOVER),
            "success": (COR_BTN_SUCCESS, COR_BTN_SUCCESS_HOVER),
            "secondary": (COR_BTN_SECONDARY, COR_BTN_SECONDARY_HOVER)
        }

        bg_color, hover_color = colors.get(btn_type, colors["primary"])
        display_text = f"{icon} {text}" if icon else text

        super().__init__(
            master,
            text=display_text,
            command=command,
            bg=bg_color,
            fg="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=25,
            pady=10,
            activebackground=hover_color,
            activeforeground="white",
            **kwargs
        )

        self.bg_color = bg_color
        self.hover_color = hover_color

        self.bind("<Enter>", lambda e: self.config(bg=self.hover_color))
        self.bind("<Leave>", lambda e: self.config(bg=self.bg_color))
