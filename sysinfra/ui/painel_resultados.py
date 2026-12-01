"""Aba "Relatório e quantitativos": estacas cadastradas, total de aço e resumo por bitola."""

import tkinter as tk
from tkinter import ttk

from .tema import COR_FUNDO, COR_HEADER
from .widgets import ModernCard


class PainelResultados(tk.Frame):
    """Tabela de estacas e card de resumo geral.

    ``on_selecionar(nome)`` é chamado quando o usuário seleciona uma estaca.
    """

    def __init__(self, parent, on_selecionar=None):
        super().__init__(parent, bg=COR_FUNDO)
        self._on_selecionar = on_selecionar

        container_rel = tk.Frame(self, bg=COR_FUNDO)
        container_rel.pack(fill="both", expand=True, padx=10, pady=10)

        self._criar_tabela_estacas(container_rel)
        self._criar_resumo(container_rel)

    def _criar_tabela_estacas(self, parent):
        card_tabela = ModernCard(parent, title="Estacas Cadastradas")
        card_tabela.pack(side="left", fill="both", expand=True, padx=(0, 10))

        cols = ("Nome", "Tipo", "Diâm (cm)", "Qtd", "Peso Total")
        self.tree_estacas = ttk.Treeview(card_tabela.content_frame, columns=cols, show="headings", height=15)

        for c in cols:
            self.tree_estacas.heading(c, text=c)

        self.tree_estacas.column("Nome", width=100, anchor="center")
        self.tree_estacas.column("Tipo", width=150)
        self.tree_estacas.column("Diâm (cm)", width=100, anchor="center")
        self.tree_estacas.column("Qtd", width=80, anchor="center")
        self.tree_estacas.column("Peso Total", width=120, anchor="e")

        self.tree_estacas.pack(fill="both", expand=True)
        self.tree_estacas.bind("<<TreeviewSelect>>", self._ao_selecionar)

    def _criar_resumo(self, parent):
        card_resumo = ModernCard(parent, title="Resumo Geral")
        card_resumo.pack(side="right", fill="y", padx=(10, 0))

        total_frame = tk.Frame(card_resumo.content_frame, bg=COR_HEADER, bd=2, relief="solid")
        total_frame.pack(fill="x", pady=(0, 15))

        tk.Label(
            total_frame,
            text="TOTAL DE AÇO",
            bg=COR_HEADER,
            fg="white",
            font=("Segoe UI", 9, "bold")
        ).pack(pady=(10, 5))

        self.lbl_total = tk.Label(
            total_frame,
            text="0,00 kg",
            bg=COR_HEADER,
            fg="#FFD700",
            font=("Segoe UI", 18, "bold")
        )
        self.lbl_total.pack(pady=(0, 10))

        cols_res = ("Bitola", "Peso")
        self.tree_resumo = ttk.Treeview(card_resumo.content_frame, columns=cols_res, show="headings", height=12)
        self.tree_resumo.heading("Bitola", text="Bitola")
        self.tree_resumo.heading("Peso", text="Peso Total")
        self.tree_resumo.column("Bitola", width=100, anchor="center")
        self.tree_resumo.column("Peso", width=120, anchor="e")
        self.tree_resumo.pack(fill="both", expand=True)

    # ------------------------------------------------------------------
    # Atualização
    # ------------------------------------------------------------------

    def adicionar_estaca(self, estaca, peso_texto="Pendente"):
        self.tree_estacas.insert("", "end", values=(
            estaca.nome,
            estaca.tipo,
            f"{estaca.d_fuste_cm:.0f}",
            estaca.qtd,
            peso_texto
        ))

    def limpar(self):
        for i in self.tree_estacas.get_children():
            self.tree_estacas.delete(i)
        for i in self.tree_resumo.get_children():
            self.tree_resumo.delete(i)

    def exibir_resumo(self, resumo_geral, total_geral):
        for bit in sorted(resumo_geral.keys()):
            self.tree_resumo.insert("", "end", values=(f"Ø {bit} mm", f"{resumo_geral[bit]:.2f} kg"))
        self.lbl_total.config(text=f"{total_geral:,.2f} kg")

    def _ao_selecionar(self, event):
        sel = self.tree_estacas.selection()
        if sel and self._on_selecionar:
            nm = self.tree_estacas.item(sel[0])['values'][0]
            self._on_selecionar(nm)
