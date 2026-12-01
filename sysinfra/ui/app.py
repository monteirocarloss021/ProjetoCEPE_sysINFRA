"""Janela principal do SysInfra: monta a interface e liga os eventos aos cálculos."""

import math
import os
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from ..calculo import calcular_quantitativos
from ..relatorio import gerar_relatorio_txt, nome_sugerido_relatorio
from .aba_recomendacoes import construir_aba_recomendacoes
from .formulario import FormularioEstaca, ValidacaoError
from .painel_resultados import PainelResultados
from .tema import (
    COR_BORDER,
    COR_CARD,
    COR_FUNDO,
    COR_HEADER,
    COR_HEADER_2,
    COR_HEADER_TEXTO,
    COR_HEADER_TEXTO_2,
    COR_PRIMARIA,
    COR_TEXT_DARK,
    COR_TEXT_LIGHT,
    aplicar_tema,
    ativar_dpi_windows,
    fonte,
    px,
)
from .visualizador import VisualizadorTecnicoAvancado
from .widgets import ModernButton

# Pasta "assets" na raiz do repositório (logos do cabeçalho)
PASTA_ASSETS = Path(__file__).resolve().parents[2] / "assets"


def _carregar_logo(nome_arquivo, altura_px):
    """Carrega o logo com ``altura_px`` de altura, mantendo a proporção.

    Usa o Pillow (redimensionamento LANCZOS, nítido) quando instalado; sem ele,
    recorre à redução inteira do próprio Tk. Procura em assets/ e depois na
    pasta atual. Retorna None se não achar o arquivo.
    """
    candidatos = [PASTA_ASSETS / nome_arquivo, Path(nome_arquivo), Path("assets") / nome_arquivo]
    for caminho in candidatos:
        if not caminho.is_file():
            continue
        try:
            from PIL import Image, ImageTk
        except ImportError:
            Image = None
        if Image is not None:
            try:
                with Image.open(caminho) as original:
                    img = original.convert("RGBA")
                largura = max(1, round(img.width * altura_px / img.height))
                img = img.resize((largura, altura_px), Image.LANCZOS)
                return ImageTk.PhotoImage(img)
            except OSError:
                pass
        try:
            img = tk.PhotoImage(file=str(caminho))
            fator = max(1, math.ceil(img.height() / altura_px))
            return img.subsample(fator, fator)
        except tk.TclError:
            continue
    return None


class SysInfraApp:
    """Aplicação desktop (Tkinter) do SysInfra."""

    def __init__(self):
        self.lista_estacas = []
        self._logos = []  # mantém referência às imagens (senão o Tk as descarta)

        ativar_dpi_windows()  # antes de criar a janela, para evitar texto borrado
        self.janela = tk.Tk()
        self.janela.title("SysInfra - Sistema de Dimensionamento de Fundações")
        self.janela.geometry("1200x800")
        self.janela.configure(bg=COR_FUNDO)
        aplicar_tema(self.janela)
        self.janela.minsize(px(1100), px(700))
        self._maximizar()

        self._criar_cabecalho()
        self._criar_rodape()  # deve ser empacotado ANTES da área rolável
        self._criar_area_rolavel()

        # A partir daqui todos os widgets vão para self.main_frame
        self._criar_titulo_pagina()

        self.formulario = FormularioEstaca(self.main_frame)
        self.formulario.pack(fill="x", padx=px(32), pady=(0, px(16)))

        self._criar_botoes()
        self._criar_abas()

    def run(self):
        self.janela.mainloop()

    # ------------------------------------------------------------------
    # Estrutura da janela
    # ------------------------------------------------------------------

    def _maximizar(self):
        try:
            self.janela.state('zoomed')  # Windows / macOS
        except tk.TclError:
            try:
                self.janela.attributes('-zoomed', True)  # Linux (X11)
            except tk.TclError:
                pass

    def _criar_cabecalho(self):
        frame_header = tk.Frame(self.janela, bg=COR_HEADER, height=px(104))
        frame_header.pack(fill="x", side="top")
        frame_header.pack_propagate(False)

        # Marca: logo ITA + nome do produto
        marca = tk.Frame(frame_header, bg=COR_HEADER)
        marca.pack(side="left", fill="y", padx=(px(28), 0))

        self._adicionar_logo(marca, "logo_ita.png", px(66), padx=(0, px(24)))
        tk.Frame(marca, bg=COR_HEADER_2, width=1).pack(side="left", fill="y", pady=px(22))

        text_container = tk.Frame(marca, bg=COR_HEADER)
        text_container.pack(side="left", padx=px(18))

        tk.Label(
            text_container,
            text="SysInfra",
            font=fonte(20, "bold"),
            fg="white",
            bg=COR_HEADER
        ).pack(anchor="w")

        tk.Label(
            text_container,
            text="Dimensionamento e quantificação de fundações profundas",
            font=fonte(9),
            fg=COR_HEADER_TEXTO,
            bg=COR_HEADER
        ).pack(anchor="w")

        # Lado direito: créditos do projeto + logo CEPE
        direita = tk.Frame(frame_header, bg=COR_HEADER)
        direita.pack(side="right", fill="y", padx=(0, px(28)))

        self._adicionar_logo(direita, "logo_cepe.png", px(84), side="right", padx=(px(22), 0))

        creditos = tk.Frame(direita, bg=COR_HEADER)
        creditos.pack(side="right")
        tk.Label(
            creditos,
            text="Projeto de Carlos Monteiro",
            font=fonte(9, "bold"),
            fg=COR_HEADER_TEXTO,
            bg=COR_HEADER,
            anchor="e",
        ).pack(anchor="e")
        tk.Label(
            creditos,
            text="ITA · CEPE 2026",
            font=fonte(9),
            fg=COR_HEADER_TEXTO_2,
            bg=COR_HEADER,
            anchor="e",
        ).pack(anchor="e")

        # Filete de destaque sob o cabeçalho
        tk.Frame(self.janela, bg=COR_PRIMARIA, height=px(3)).pack(fill="x", side="top")

    def _adicionar_logo(self, parent, nome_arquivo, altura_px, side="left", padx=0):
        img = _carregar_logo(nome_arquivo, altura_px)
        if img is not None:
            self._logos.append(img)
            tk.Label(parent, image=img, bg=COR_HEADER).pack(side=side, padx=padx)

    def _criar_rodape(self):
        footer = tk.Frame(self.janela, bg=COR_CARD, height=px(34))
        footer.pack(side="bottom", fill="x")
        footer.pack_propagate(False)
        tk.Frame(footer, bg=COR_BORDER, height=1).pack(fill="x", side="top")

        tk.Label(
            footer,
            text="© 2026 Instituto Tecnológico de Aeronáutica (ITA)  ·  Desenvolvido por Carlos Monteiro - DT-INF",
            bg=COR_CARD,
            fg=COR_TEXT_LIGHT,
            font=fonte(8)
        ).pack(side="left", padx=px(32))

        tk.Label(
            footer,
            text="ABNT NBR 6122  ·  NBR 6118  ·  NBR 7480",
            bg=COR_CARD,
            fg=COR_TEXT_LIGHT,
            font=fonte(8)
        ).pack(side="right", padx=px(32))

    def _criar_titulo_pagina(self):
        titulo = tk.Frame(self.main_frame, bg=COR_FUNDO)
        titulo.pack(fill="x", padx=px(32), pady=(px(26), px(18)))

        tk.Label(
            titulo,
            text="Quantitativo de aço em estacas",
            font=fonte(20, "bold"),
            fg=COR_TEXT_DARK,
            bg=COR_FUNDO,
            anchor="w",
        ).pack(fill="x")

        tk.Label(
            titulo,
            text="Informe a geometria e a armadura, adicione as estacas da obra e calcule o consumo de aço por bitola.",
            font=fonte(10),
            fg=COR_TEXT_LIGHT,
            bg=COR_FUNDO,
            anchor="w",
        ).pack(fill="x", pady=(px(4), 0))

    def _criar_area_rolavel(self):
        """Canvas + scrollbar entre cabeçalho e rodapé (roda do mouse, PgUp/PgDn, Home/End)."""
        self._main_canvas = tk.Canvas(self.janela, bg=COR_FUNDO, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.janela, orient="vertical", command=self._main_canvas.yview)
        self._main_canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        self._main_canvas.pack(side="left", fill="both", expand=True)

        self.main_frame = tk.Frame(self._main_canvas, bg=COR_FUNDO)
        canvas_window = self._main_canvas.create_window((0, 0), window=self.main_frame, anchor="nw")

        # Atualiza a região de scroll quando o conteúdo muda de tamanho
        self.main_frame.bind(
            "<Configure>",
            lambda e: self._main_canvas.configure(scrollregion=self._main_canvas.bbox("all"))
        )
        # Estica o frame interno para sempre preencher a largura do canvas
        self._main_canvas.bind(
            "<Configure>",
            lambda e: self._main_canvas.itemconfig(canvas_window, width=e.width)
        )

        canvas = self._main_canvas
        self.janela.bind_all("<MouseWheel>", self._on_mousewheel)                      # Windows / macOS
        self.janela.bind_all("<Button-4>", lambda e: canvas.yview_scroll(-1, "units"))  # Linux (cima)
        self.janela.bind_all("<Button-5>", lambda e: canvas.yview_scroll(1, "units"))   # Linux (baixo)

        self.janela.bind_all("<Prior>", lambda e: canvas.yview_scroll(-5, "units"))     # Page Up
        self.janela.bind_all("<Next>", lambda e: canvas.yview_scroll(5, "units"))       # Page Down
        self.janela.bind_all("<Home>", lambda e: canvas.yview_moveto(0))
        self.janela.bind_all("<End>", lambda e: canvas.yview_moveto(1))

    def _on_mousewheel(self, event):
        self._main_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _criar_botoes(self):
        barra = tk.Frame(
            self.main_frame,
            bg=COR_CARD,
            highlightthickness=1,
            highlightbackground=COR_BORDER,
        )
        barra.pack(fill="x", padx=px(32), pady=(0, px(24)))

        dica = tk.Frame(barra, bg=COR_CARD)
        dica.pack(side="left", padx=px(20), pady=px(14))
        tk.Label(
            dica,
            text="Fluxo de trabalho",
            font=fonte(10, "bold"),
            fg=COR_TEXT_DARK,
            bg=COR_CARD,
            anchor="w",
        ).pack(fill="x")
        tk.Label(
            dica,
            text="1. Adicione cada estaca    2. Calcule os quantitativos    3. Exporte o memorial de cálculo",
            font=fonte(9),
            fg=COR_TEXT_LIGHT,
            bg=COR_CARD,
            anchor="w",
        ).pack(fill="x")

        btn_container = tk.Frame(barra, bg=COR_CARD)
        btn_container.pack(side="right", padx=px(16), pady=px(14))

        ModernButton(btn_container, "Exportar relatório (.txt)", self.salvar_click, "secondary", "⤓").pack(side="right", padx=(px(8), 0))
        ModernButton(btn_container, "Calcular quantitativos", self.calcular_click, "primary", "▶").pack(side="right", padx=(px(8), 0))
        ModernButton(btn_container, "Adicionar estaca", self.adicionar_click, "success", "+").pack(side="right")

    def _criar_abas(self):
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(fill="both", expand=True, padx=px(32), pady=(0, px(28)))

        # Aba 1: relatório e quantitativos
        self.painel = PainelResultados(self.notebook, on_selecionar=self._selecionar_estaca)
        self.notebook.add(self.painel, text="Relatório e quantitativos")

        # Aba 2: detalhamento técnico
        tab_desenho = tk.Frame(self.notebook, bg=COR_FUNDO)
        self.notebook.add(tab_desenho, text="Detalhamento técnico")
        self.visualizador = VisualizadorTecnicoAvancado(tab_desenho)
        self.visualizador.pack(fill="both", expand=True, pady=(px(16), 0))

        # Aba 3: tabelas de recomendação
        construir_aba_recomendacoes(self.notebook, self._on_mousewheel)

    # ------------------------------------------------------------------
    # Ações dos botões
    # ------------------------------------------------------------------

    def adicionar_click(self):
        try:
            e = self.formulario.criar_estaca()

            self.lista_estacas.append(e)
            self.painel.adicionar_estaca(e, "Pendente")

            self.visualizador.set_estaca(e)
            self.notebook.select(1)

            self.formulario.limpar_identificacao()
            messagebox.showinfo("Sucesso", f"Estaca '{e.nome}' adicionada com sucesso!")

        except ValidacaoError as aviso:
            messagebox.showwarning("Atenção", str(aviso))
        except ValueError:
            messagebox.showerror("Erro de Validação", "Verifique se todos os campos numéricos foram preenchidos corretamente!")
        except Exception as ex:
            messagebox.showerror("Erro", f"Erro ao adicionar estaca: {str(ex)}")

    def calcular_click(self):
        if not self.lista_estacas:
            messagebox.showwarning("Atenção", "Nenhuma estaca foi adicionada ainda!")
            return

        total_geral = 0
        resumo_geral = {}

        self.painel.limpar()

        for e in self.lista_estacas:
            res = calcular_quantitativos(e)
            peso = sum(res.values())
            total_geral += peso

            self.painel.adicionar_estaca(e, f"{peso:.2f} kg")

            for bit, p in res.items():
                resumo_geral[bit] = resumo_geral.get(bit, 0) + p

        self.painel.exibir_resumo(resumo_geral, total_geral)
        self.notebook.select(0)
        messagebox.showinfo("Cálculo Concluído", f"Processadas {len(self.lista_estacas)} estaca(s).\nPeso total de aço: {total_geral:.2f} kg")

    def salvar_click(self):
        if not self.lista_estacas:
            messagebox.showwarning("Atenção", "Nenhuma estaca para exportar!")
            return

        try:
            nome_arquivo = filedialog.asksaveasfilename(
                title="Salvar Relatório Técnico",
                initialfile=nome_sugerido_relatorio(),
                defaultextension=".txt",
                filetypes=[("Arquivo de Texto", "*.txt"), ("Todos os Arquivos", "*.*")]
            )

            if not nome_arquivo:
                return

            total_estacas, total_peso = gerar_relatorio_txt(self.lista_estacas, nome_arquivo)

            messagebox.showinfo(
                "Exportação Concluída",
                f"Relatório técnico completo salvo com sucesso!\n\n"
                f"Arquivo: {os.path.basename(nome_arquivo)}\n"
                f"Local: {os.path.dirname(os.path.abspath(nome_arquivo))}\n\n"
                f"Total de estacas: {total_estacas}\n"
                f"Peso total de aço: {total_peso:.2f} kg"
            )
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao salvar relatório: {str(e)}")

    # ------------------------------------------------------------------
    # Seleção na tabela
    # ------------------------------------------------------------------

    def _selecionar_estaca(self, nome):
        for est in self.lista_estacas:
            if est.nome == nome:
                self.visualizador.set_estaca(est)
                break


def main():
    SysInfraApp().run()
