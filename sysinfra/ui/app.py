"""Janela principal do SysInfra: monta a interface e liga os eventos aos cálculos."""

import os
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from ..calculo import calcular_quantitativos
from ..relatorio import gerar_relatorio_txt, nome_sugerido_relatorio
from .aba_recomendacoes import construir_aba_recomendacoes
from .formulario import FormularioEstaca, ValidacaoError
from .painel_resultados import PainelResultados
from .tema import COR_CARD, COR_FUNDO, COR_HEADER, COR_TEXT_DARK
from .visualizador import VisualizadorTecnicoAvancado
from .widgets import ModernButton

# Pasta "assets" na raiz do repositório (logos do cabeçalho)
PASTA_ASSETS = Path(__file__).resolve().parents[2] / "assets"


def _carregar_logo(nome_arquivo, fator_reducao):
    """Procura o logo em assets/, depois na pasta atual. Retorna None se não achar."""
    candidatos = [PASTA_ASSETS / nome_arquivo, Path(nome_arquivo), Path("assets") / nome_arquivo]
    for caminho in candidatos:
        try:
            return tk.PhotoImage(file=str(caminho)).subsample(fator_reducao, fator_reducao)
        except (tk.TclError, OSError):
            continue
    return None


class SysInfraApp:
    """Aplicação desktop (Tkinter) do SysInfra."""

    def __init__(self):
        self.lista_estacas = []
        self._logos = []  # mantém referência às imagens (senão o Tk as descarta)

        self.janela = tk.Tk()
        self.janela.title("SysInfra - Sistema de Dimensionamento de Fundações")
        self.janela.geometry("1200x800")
        self.janela.configure(bg=COR_FUNDO)
        self._maximizar()

        self._criar_cabecalho()
        self._criar_rodape()  # deve ser empacotado ANTES da área rolável
        self._criar_area_rolavel()

        # A partir daqui todos os widgets vão para self.main_frame
        self.formulario = FormularioEstaca(self.main_frame)
        self.formulario.pack(fill="x", padx=25, pady=15)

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
        frame_header = tk.Frame(self.janela, bg=COR_HEADER, height=100)
        frame_header.pack(fill="x", side="top")
        frame_header.pack_propagate(False)

        header_content = tk.Frame(frame_header, bg=COR_HEADER)
        header_content.pack(expand=True)

        self._adicionar_logo(header_content, "logo_ita.png", 5)

        text_container = tk.Frame(header_content, bg=COR_HEADER)
        text_container.pack(side="left", padx=30)

        tk.Label(
            text_container,
            text="SysInfra",
            font=("Segoe UI", 20, "bold"),
            fg="white",
            bg=COR_HEADER
        ).pack(anchor="w")

        tk.Label(
            text_container,
            text="Sistema de Dimensionamento e Quantificação de Fundações Profundas",
            font=("Segoe UI", 10),
            fg="#B0C4DE",
            bg=COR_HEADER
        ).pack(anchor="w")

        tk.Label(
            text_container,
            text="Projeto ASP Monteiro | ITA-CEPE 2026",
            font=("Segoe UI", 9, "italic"),
            fg="#8AA8C8",
            bg=COR_HEADER
        ).pack(anchor="w", pady=(3, 0))

        self._adicionar_logo(header_content, "logo_cepe.png", 14)

    def _adicionar_logo(self, parent, nome_arquivo, fator_reducao):
        img = _carregar_logo(nome_arquivo, fator_reducao)
        if img is not None:
            self._logos.append(img)
            tk.Label(parent, image=img, bg=COR_HEADER).pack(side="left", padx=20)

    def _criar_rodape(self):
        footer = tk.Frame(self.janela, bg=COR_HEADER, height=35)
        footer.pack(side="bottom", fill="x")
        footer.pack_propagate(False)

        tk.Label(
            footer,
            text="© 2026 Instituto Tecnológico de Aeronáutica (ITA) | Desenvolvido por Asp Monteiro - DT-INF",
            bg=COR_HEADER,
            fg="#B0C4DE",
            font=("Segoe UI", 8)
        ).pack(pady=8)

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
        frame_btns = tk.Frame(self.main_frame, bg=COR_FUNDO)
        frame_btns.pack(fill="x", padx=25, pady=(0, 15))

        btn_container = tk.Frame(frame_btns, bg=COR_FUNDO)
        btn_container.pack()

        ModernButton(btn_container, "ADICIONAR ESTACA", self.adicionar_click, "success", "✚").pack(side="left", padx=5)
        ModernButton(btn_container, "CALCULAR QUANTITATIVOS", self.calcular_click, "primary", "▶").pack(side="left", padx=5)
        ModernButton(btn_container, "EXPORTAR RELATÓRIO (.TXT)", self.salvar_click, "secondary", "📄").pack(side="left", padx=5)

    def _criar_abas(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background=COR_FUNDO, borderwidth=0)
        style.configure(
            "TNotebook.Tab",
            background=COR_CARD,
            foreground=COR_TEXT_DARK,
            padding=[20, 10],
            font=("Segoe UI", 10, "bold")
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", COR_HEADER)],
            foreground=[("selected", "white")]
        )

        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(fill="both", expand=True, padx=25, pady=(0, 15))

        # Aba 1: relatório e quantitativos
        self.painel = PainelResultados(self.notebook, on_selecionar=self._selecionar_estaca)
        self.notebook.add(self.painel, text="📊  RELATÓRIO E QUANTITATIVOS")

        # Aba 2: detalhamento técnico
        tab_desenho = tk.Frame(self.notebook, bg="white")
        self.notebook.add(tab_desenho, text="📐  DETALHAMENTO TÉCNICO")
        self.visualizador = VisualizadorTecnicoAvancado(tab_desenho)
        self.visualizador.pack(fill="both", expand=True, padx=10, pady=10)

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
