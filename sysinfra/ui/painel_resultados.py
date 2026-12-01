"""Aba "Relatório e quantitativos": estacas cadastradas, total de aço e resumo por bitola."""

import tkinter as tk

from .tema import COR_FUNDO, px
from .widgets import KpiTile, ModernCard, TabelaPlanilha


class PainelResultados(tk.Frame):
    """Tabela de estacas, indicadores e resumo por bitola.

    ``on_selecionar(nome)`` é chamado quando o usuário seleciona uma estaca.
    """

    def __init__(self, parent, on_selecionar=None):
        super().__init__(parent, bg=COR_FUNDO)
        self._on_selecionar = on_selecionar
        self._qtd_total = 0

        container_rel = tk.Frame(self, bg=COR_FUNDO)
        container_rel.pack(fill="both", expand=True, padx=0, pady=(px(16), 0))

        self._criar_resumo(container_rel)
        self._criar_tabela_estacas(container_rel)

    def _criar_tabela_estacas(self, parent):
        card_tabela = ModernCard(
            parent,
            title="Estacas cadastradas",
            subtitle="Selecione uma linha para ver o detalhamento técnico",
            padding=24,
        )
        card_tabela.pack(side="left", fill="both", expand=True, padx=(0, px(16)))

        self.tabela_estacas = TabelaPlanilha(
            card_tabela.content_frame,
            colunas=[
                ("Identificação", "w", 2),
                ("Tipo de estaca", "w", 3),
                ("Diâmetro (cm)", "e", 2),
                ("Quantidade", "e", 2),
                ("Peso total", "e", 2),
            ],
            on_selecionar=self._ao_selecionar,
            texto_vazio="Nenhuma estaca adicionada ainda",
        )
        self.tabela_estacas.pack(fill="x", anchor="n")

    def _criar_resumo(self, parent):
        coluna = tk.Frame(parent, bg=COR_FUNDO, width=px(380))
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

        card_resumo = ModernCard(coluna, title="Resumo por bitola", subtitle="Consumo de aço por diâmetro", padding=20)
        card_resumo.pack(fill="both", expand=True)

        self.tabela_resumo = TabelaPlanilha(
            card_resumo.content_frame,
            colunas=[
                ("Bitola", "w", 3),
                ("Peso total", "e", 3),
                ("%", "e", 2),
            ],
            texto_vazio="Calcule os quantitativos",
        )
        self.tabela_resumo.pack(fill="x", anchor="n")

    # ------------------------------------------------------------------
    # Atualização
    # ------------------------------------------------------------------

    def adicionar_estaca(self, estaca, peso_texto="Pendente"):
        self.tabela_estacas.adicionar((
            estaca.nome,
            estaca.tipo,
            f"{estaca.d_fuste_cm:.0f}",
            estaca.qtd,
            peso_texto
        ))
        self._qtd_total += estaca.qtd
        self.tabela_estacas.definir_total(("Total", "", "", self._qtd_total, "—"))
        self._lbl_qtd_estacas.config(text=str(len(self.tabela_estacas.linhas())))

    def limpar(self):
        self.tabela_estacas.limpar()
        self.tabela_resumo.limpar()
        self._qtd_total = 0
        self._lbl_qtd_estacas.config(text="0")
        self._lbl_qtd_bitolas.config(text="0")

    def exibir_resumo(self, resumo_geral, total_geral):
        for bit in sorted(resumo_geral.keys()):
            peso = resumo_geral[bit]
            participacao = 100 * peso / total_geral if total_geral else 0
            self.tabela_resumo.adicionar((f"Ø {bit} mm", f"{peso:.2f} kg", f"{participacao:.1f}"))
        self.tabela_resumo.definir_total(("Total", f"{total_geral:.2f} kg", "100.0"))
        self.tabela_estacas.definir_total(("Total", "", "", self._qtd_total, f"{total_geral:.2f} kg"))
        self.lbl_total.config(text=f"{total_geral:,.2f} kg")
        self._lbl_qtd_bitolas.config(text=str(len(resumo_geral)))

    def _ao_selecionar(self, valores):
        if self._on_selecionar:
            self._on_selecionar(valores[0])
