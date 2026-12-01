"""Aba "Relatório e quantitativos": estacas cadastradas, total de aço e resumo por bitola."""

import tkinter as tk
from tkinter import ttk

from .tema import COR_CARD, COR_FUNDO, COR_SUPERFICIE_2, px
from .widgets import KpiTile, ModernCard


def _configurar_listras(tree):
    tree.tag_configure("par", background=COR_CARD)
    tree.tag_configure("impar", background=COR_SUPERFICIE_2)


class PainelResultados(tk.Frame):
    """Tabela de estacas, indicadores e resumo por bitola.

    ``on_selecionar(nome)`` é chamado quando o usuário seleciona uma estaca.
    """

    def __init__(self, parent, on_selecionar=None):
        super().__init__(parent, bg=COR_FUNDO)
        self._on_selecionar = on_selecionar

        container_rel = tk.Frame(self, bg=COR_FUNDO)
        container_rel.pack(fill="both", expand=True, padx=0, pady=(px(16), 0))

        self._criar_resumo(container_rel)
        self._criar_tabela_estacas(container_rel)

    def _criar_tabela_estacas(self, parent):
        card_tabela = ModernCard(
            parent,
            title="Estacas cadastradas",
            subtitle="Selecione uma linha para ver o detalhamento técnico",
            padding=0,
        )
        card_tabela.pack(side="left", fill="both", expand=True, padx=(0, px(16)))

        cols = ("Nome", "Tipo", "Diâm (cm)", "Qtd", "Peso Total")
        self.tree_estacas = ttk.Treeview(card_tabela.content_frame, columns=cols, show="headings", height=12)

        titulos = {"Diâm (cm)": "DIÂMETRO (cm)", "Qtd": "QUANTIDADE", "Peso Total": "PESO TOTAL"}
        for c in cols:
            self.tree_estacas.heading(c, text=titulos.get(c, c.upper()))

        self.tree_estacas.column("Nome", width=px(110), anchor="w")
        self.tree_estacas.column("Tipo", width=px(170), anchor="w")
        self.tree_estacas.column("Diâm (cm)", width=px(110), anchor="center")
        self.tree_estacas.column("Qtd", width=px(100), anchor="center")
        self.tree_estacas.column("Peso Total", width=px(140), anchor="e")
        self.tree_estacas.heading("Nome", anchor="w")
        self.tree_estacas.heading("Tipo", anchor="w")
        self.tree_estacas.heading("Peso Total", anchor="e")
        _configurar_listras(self.tree_estacas)

        self.tree_estacas.pack(fill="both", expand=True, padx=1, pady=(0, 1))
        self.tree_estacas.bind("<<TreeviewSelect>>", self._ao_selecionar)

    def _criar_resumo(self, parent):
        coluna = tk.Frame(parent, bg=COR_FUNDO, width=px(340))
        coluna.pack(side="right", fill="y")
        coluna.pack_propagate(False)

        kpi_total = KpiTile(coluna, "Total de aço", "0,00 kg", "Soma de todas as estacas calculadas", escuro=True)
        kpi_total.pack(fill="x")
        self.lbl_total = kpi_total.lbl_valor

        linha = tk.Frame(coluna, bg=COR_FUNDO)
        linha.pack(fill="x", pady=px(12))
        kpi_estacas = KpiTile(linha, "Estacas", "0", "tipos cadastrados")
        kpi_estacas.pack(side="left", fill="both", expand=True, padx=(0, px(6)))
        kpi_bitolas = KpiTile(linha, "Bitolas", "0", "diâmetros de aço")
        kpi_bitolas.pack(side="left", fill="both", expand=True, padx=(px(6), 0))
        self._lbl_qtd_estacas = kpi_estacas.lbl_valor
        self._lbl_qtd_bitolas = kpi_bitolas.lbl_valor

        card_resumo = ModernCard(coluna, title="Resumo por bitola", padding=0)
        card_resumo.pack(fill="both", expand=True)

        cols_res = ("Bitola", "Peso")
        self.tree_resumo = ttk.Treeview(card_resumo.content_frame, columns=cols_res, show="headings", height=8)
        self.tree_resumo.heading("Bitola", text="BITOLA", anchor="w")
        self.tree_resumo.heading("Peso", text="PESO TOTAL", anchor="e")
        self.tree_resumo.column("Bitola", width=px(120), anchor="w")
        self.tree_resumo.column("Peso", width=px(140), anchor="e")
        _configurar_listras(self.tree_resumo)
        self.tree_resumo.pack(fill="both", expand=True, padx=1, pady=(0, 1))

    # ------------------------------------------------------------------
    # Atualização
    # ------------------------------------------------------------------

    def adicionar_estaca(self, estaca, peso_texto="Pendente"):
        listra = "impar" if len(self.tree_estacas.get_children()) % 2 else "par"
        self.tree_estacas.insert("", "end", tags=(listra,), values=(
            estaca.nome,
            estaca.tipo,
            f"{estaca.d_fuste_cm:.0f}",
            estaca.qtd,
            peso_texto
        ))
        self._lbl_qtd_estacas.config(text=str(len(self.tree_estacas.get_children())))

    def limpar(self):
        for i in self.tree_estacas.get_children():
            self.tree_estacas.delete(i)
        for i in self.tree_resumo.get_children():
            self.tree_resumo.delete(i)
        self._lbl_qtd_estacas.config(text="0")
        self._lbl_qtd_bitolas.config(text="0")

    def exibir_resumo(self, resumo_geral, total_geral):
        for n, bit in enumerate(sorted(resumo_geral.keys())):
            listra = "impar" if n % 2 else "par"
            self.tree_resumo.insert("", "end", tags=(listra,), values=(f"Ø {bit} mm", f"{resumo_geral[bit]:.2f} kg"))
        self.lbl_total.config(text=f"{total_geral:,.2f} kg")
        self._lbl_qtd_bitolas.config(text=str(len(resumo_geral)))

    def _ao_selecionar(self, event):
        sel = self.tree_estacas.selection()
        if sel and self._on_selecionar:
            nm = self.tree_estacas.item(sel[0])['values'][0]
            self._on_selecionar(nm)
