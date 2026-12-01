"""Visualizador técnico: desenha seção, vista lateral e detalhes da estaca selecionada."""

import math
import tkinter as tk

from .tema import (
    COR_ACCENT,
    COR_ACO,
    COR_ACO_SOMBRA,
    COR_BORDER,
    COR_CARD,
    COR_CONCRETO,
    COR_CONCRETO_PONTA,
    COR_CONCRETO_SOMBRA,
    COR_ESTRIBO,
    COR_FUNDO,
    COR_HEADER,
    COR_PRIMARIA_SUAVE,
    COR_SUPERFICIE_2,
    COR_TEXT_DARK,
    COR_TEXT_LIGHT,
    COR_TEXTO_SUTIL,
    fonte,
    fonte_mono,
    px,
)


class VisualizadorTecnicoAvancado(tk.Frame):
    """Canvas com quatro modos: completa, seção A-A, vista lateral e detalhes construtivos."""

    def __init__(self, parent, **kwargs):
        super().__init__(
            parent,
            bg=COR_CARD,
            highlightthickness=1,
            highlightbackground=COR_BORDER,
            **kwargs
        )
        self.estaca_atual = None

        control_frame = tk.Frame(self, bg=COR_CARD)
        control_frame.pack(fill="x", padx=px(20), pady=(px(14), px(12)))

        tk.Label(
            control_frame,
            text="Visualização",
            font=fonte(12, "bold"),
            bg=COR_CARD,
            fg=COR_TEXT_DARK
        ).pack(side="left")

        self.view_var = tk.StringVar(value="completa")

        views = [
            ("Completa", "completa"),
            ("Seção A-A", "secao"),
            ("Vista Lateral", "lateral"),
            ("Detalhes Construtivos", "detalhes")
        ]

        # Controle segmentado (radiobuttons sem indicador)
        segmentos = tk.Frame(control_frame, bg=COR_SUPERFICIE_2, highlightthickness=1, highlightbackground=COR_BORDER)
        segmentos.pack(side="right")
        for text, val in views:
            tk.Radiobutton(
                segmentos,
                text=text,
                variable=self.view_var,
                value=val,
                indicatoron=0,
                font=fonte(9, "bold"),
                bg=COR_SUPERFICIE_2,
                fg=COR_TEXT_LIGHT,
                selectcolor=COR_PRIMARIA_SUAVE,
                activebackground=COR_FUNDO,
                activeforeground=COR_TEXT_DARK,
                relief="flat",
                offrelief="flat",
                bd=0,
                padx=px(14),
                pady=px(7),
                cursor="hand2",
                highlightthickness=0,
                command=self.desenhar
            ).pack(side="left", padx=px(2), pady=px(2))

        tk.Frame(self, bg=COR_BORDER, height=1).pack(fill="x")

        self.canvas = tk.Canvas(self, bg=COR_CARD, highlightthickness=0, height=px(560))
        self.canvas.pack(fill="both", expand=True, padx=1, pady=1)

        self.canvas.bind("<Configure>", lambda e: self.agendar_redesenho())
        self._after_id = None

    def set_estaca(self, estaca):
        self.estaca_atual = estaca
        self.desenhar()

    def agendar_redesenho(self):
        if self._after_id:
            self.after_cancel(self._after_id)
        self._after_id = self.after(100, self.desenhar)

    def desenhar(self):
        self.canvas.delete("all")

        if not self.estaca_atual:
            w = self.canvas.winfo_width()
            h = self.canvas.winfo_height()
            self.canvas.create_text(
                w/2, h/2,
                text="Adicione uma estaca ou selecione uma linha na tabela para ver o detalhamento",
                fill=COR_TEXTO_SUTIL,
                font=fonte(11, "italic")
            )
            return

        view_mode = self.view_var.get()

        if view_mode == "completa":
            self.desenhar_completa()
        elif view_mode == "secao":
            self.desenhar_secao()
        elif view_mode == "lateral":
            self.desenhar_lateral()
        elif view_mode == "detalhes":
            self.desenhar_detalhes_construtivos()

    def desenhar_completa(self):
        e = self.estaca_atual
        eh_helice = (e.tipo == "Hélice Contínua")

        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        if w < 50 or h < 50: return

        margem = 60

        self.canvas.create_text(
            w/2, 25,
            text=f"DETALHAMENTO TÉCNICO - {e.nome} ({e.tipo})",
            font=fonte(13, "bold"),
            fill=COR_HEADER
        )

        self.canvas.create_line(
            margem, 45, w - margem, 45,
            fill=COR_BORDER, width=2
        )

        centro_x_secao = w * 0.28
        centro_y_secao = h * 0.52
        centro_x_perfil = w * 0.72
        y_inicio_perfil = 70

        altura_util_perfil = h - y_inicio_perfil - 60
        largura_util_secao = min(w * 0.35, h - 100)

        escala_secao = min(largura_util_secao, altura_util_perfil * 0.6) / (e.d_fuste_cm * 1.2)

        r_concreto = (e.d_fuste_cm / 2) * escala_secao
        r_estribo = ((e.d_fuste_cm / 2) - e.cobrimento_cm) * escala_secao

        self.canvas.create_text(
            centro_x_secao, y_inicio_perfil - 10,
            text="SEÇÃO A-A",
            font=fonte(11, "bold"),
            fill=COR_TEXT_DARK
        )

        for i in range(3, 0, -1):
            shade = 240 + i * 3
            color = f"#{shade:02x}{shade:02x}{shade:02x}"
            self.canvas.create_oval(
                centro_x_secao - r_concreto + i, centro_y_secao - r_concreto + i,
                centro_x_secao + r_concreto - i, centro_y_secao + r_concreto - i,
                fill=color, outline=""
            )

        self.canvas.create_oval(
            centro_x_secao - r_concreto, centro_y_secao - r_concreto,
            centro_x_secao + r_concreto, centro_y_secao + r_concreto,
            fill="", outline=COR_TEXT_DARK, width=2
        )

        self.canvas.create_oval(
            centro_x_secao - r_estribo, centro_y_secao - r_estribo,
            centro_x_secao + r_estribo, centro_y_secao + r_estribo,
            outline=COR_ESTRIBO, width=2, dash=(6, 3)
        )

        if e.longitudinal:
            n = e.longitudinal[0]['n']
            phi_mm = e.longitudinal[0]['phi']
            r_barra_px = max(3, (phi_mm / 15) * escala_secao * 2.5)
            r_pos = r_estribo - r_barra_px - 3

            angle_step = 360 / n
            for i in range(n):
                rad = math.radians(i * angle_step - 90)
                bx = centro_x_secao + r_pos * math.cos(rad)
                by = centro_y_secao + r_pos * math.sin(rad)

                self.canvas.create_oval(
                    bx - r_barra_px + 1, by - r_barra_px + 1,
                    bx + r_barra_px + 1, by + r_barra_px + 1,
                    fill=COR_ACO_SOMBRA, outline=""
                )

                self.canvas.create_oval(
                    bx - r_barra_px, by - r_barra_px,
                    bx + r_barra_px, by + r_barra_px,
                    fill=COR_ACO, outline="white", width=1.5
                )

        self.canvas.create_text(
            centro_x_secao, centro_y_secao + r_concreto + 35,
            text=f"Ø {e.d_fuste_cm:.0f} cm",
            font=fonte_mono(10, "bold"),
            fill=COR_TEXT_DARK
        )

        x_chamada = centro_x_secao + r_concreto + 15
        y_chamada = centro_y_secao - r_concreto - 15

        self.canvas.create_line(
            centro_x_secao + r_estribo * 0.7, centro_y_secao - r_estribo * 0.7,
            x_chamada, y_chamada,
            fill=COR_ACCENT, width=1.5, arrow=tk.LAST
        )

        qtd_bars = e.longitudinal[0]['n'] if e.longitudinal else 0
        bit_bars = e.longitudinal[0]['phi'] if e.longitudinal else 0

        self.canvas.create_text(
            x_chamada + 5, y_chamada,
            text=f"N1: {qtd_bars} Ø {bit_bars} mm",
            anchor="w",
            font=fonte_mono(9, "bold"),
            fill=COR_ACCENT
        )

        self.canvas.create_text(
            centro_x_perfil, y_inicio_perfil - 10,
            text="VISTA LATERAL",
            font=fonte(11, "bold"),
            fill=COR_TEXT_DARK
        )

        y_top = y_inicio_perfil + 10
        y_bot_rect = h - 70
        x_esq = centro_x_perfil - r_concreto
        x_dir = centro_x_perfil + r_concreto

        self.canvas.create_rectangle(
            x_esq + 2, y_top + 2, x_dir + 2, y_bot_rect + 2,
            fill=COR_CONCRETO_SOMBRA, outline=""
        )

        self.canvas.create_rectangle(
            x_esq, y_top, x_dir, y_bot_rect,
            fill=COR_CONCRETO, outline=COR_TEXT_DARK, width=2
        )

        self.desenhar_linha_corte_melhorada(x_esq, x_dir, y_top)

        if eh_helice:
            altura_ponta = 45
            y_fim_ponta = y_bot_rect + altura_ponta

            pts_ponta = [
                x_esq, y_bot_rect,
                x_dir, y_bot_rect,
                centro_x_perfil, y_fim_ponta
            ]

            self.canvas.create_polygon(
                pts_ponta,
                fill=COR_CONCRETO_PONTA,
                outline=COR_TEXT_DARK,
                width=2
            )

            self.canvas.create_text(
                x_dir + 10, y_bot_rect + 22,
                text="Ponta\nCônica",
                anchor="w",
                font=fonte(8, "italic"),
                fill=COR_TEXT_LIGHT,
                justify="left"
            )
        else:
            self.desenhar_linha_corte_melhorada(x_esq, x_dir, y_bot_rect)

        margem_int = r_concreto - r_estribo
        y_arm_bot = y_bot_rect - 12

        self.canvas.create_line(
            x_esq + margem_int + 5, y_top + 8,
            x_esq + margem_int + 5, y_arm_bot,
            fill=COR_ACO, width=4
        )

        self.canvas.create_line(
            x_dir - margem_int - 5, y_top + 8,
            x_dir - margem_int - 5, y_arm_bot,
            fill=COR_ACO, width=4
        )

        if e.longitudinal and e.longitudinal[0]['n'] > 4:
            self.canvas.create_line(
                centro_x_perfil, y_top + 8,
                centro_x_perfil, y_arm_bot,
                fill=COR_ACO, width=2, dash=(5, 5)
            )

        if e.transversal:
            tipo = e.transversal['tipo']
            passo_px = 22
            y_curr = y_top + 20
            x_est_esq = centro_x_perfil - r_estribo
            x_est_dir = centro_x_perfil + r_estribo

            while y_curr < y_arm_bot - 10:
                if tipo == 'Helicoidal':
                    self.canvas.create_line(
                        x_est_esq, y_curr,
                        x_est_dir, y_curr + passo_px * 0.75,
                        fill=COR_ESTRIBO, width=2, smooth=True
                    )
                else:
                    self.canvas.create_line(
                        x_est_esq, y_curr,
                        x_est_dir, y_curr,
                        fill=COR_ESTRIBO, width=2
                    )
                y_curr += passo_px

            if eh_helice:
                y_anel = (y_top + y_bot_rect) / 2
                self.canvas.create_line(
                    x_est_esq - 3, y_anel,
                    x_est_dir + 3, y_anel,
                    fill=COR_ACO_SOMBRA, width=4
                )

                self.canvas.create_text(
                    x_esq - 20, y_anel,  # fora do concreto, à esquerda da cota
                    text="N3",
                    anchor="e",
                    font=fonte_mono(9, "bold"),
                    fill=COR_ACO_SOMBRA
                )

        meio_y = (y_top + y_bot_rect) / 2

        if e.transversal:
            lbl_estribo = f"N2: {e.transversal['tipo']}\nØ {e.transversal['phi']} mm\nc/ {e.transversal['s_cm']} cm"
            self.canvas.create_text(
                x_dir + 10, meio_y - 30,
                text=lbl_estribo,
                anchor="w",
                font=fonte_mono(9),
                fill=COR_ACCENT,
                justify="left"
            )

        self.canvas.create_line(
            x_esq - 15, y_top + 8,
            x_esq - 15, y_arm_bot,
            fill=COR_TEXT_LIGHT, width=1.5,
            arrow=tk.BOTH
        )

        # Abaixo do meio, para não sobrepor o rótulo do anel N3 (desenhado no meio)
        self.canvas.create_text(
            x_esq - 20, meio_y + 45,
            text=f"L arm:\n{e.l_arm:.2f} m",
            anchor="e",
            font=fonte_mono(8),
            fill=COR_TEXT_DARK,
            justify="right"
        )

        self.canvas.create_line(
            x_esq, y_top + 5,
            x_esq + margem_int + 5, y_top + 5,
            fill=COR_ACCENT, width=1.5,
            arrow=tk.BOTH
        )

        self.canvas.create_text(
            x_esq + margem_int/2, y_top - 5,
            text=f"c={e.cobrimento_cm:.0f}cm",
            font=fonte_mono(7),
            fill=COR_ACCENT
        )

    def desenhar_secao(self):
        e = self.estaca_atual
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()

        self.canvas.create_text(
            w/2, 30,
            text=f"SEÇÃO TRANSVERSAL A-A - {e.nome}",
            font=fonte(14, "bold"),
            fill=COR_HEADER
        )

        centro_x = w / 2
        centro_y = h / 2

        escala = min(w, h) * 0.35 / e.d_fuste_cm

        r_concreto = (e.d_fuste_cm / 2) * escala
        r_estribo = ((e.d_fuste_cm / 2) - e.cobrimento_cm) * escala

        for i in range(5, 0, -1):
            shade = 235 + i * 3
            color = f"#{shade:02x}{shade:02x}{shade:02x}"
            self.canvas.create_oval(
                centro_x - r_concreto + i*2, centro_y - r_concreto + i*2,
                centro_x + r_concreto - i*2, centro_y + r_concreto - i*2,
                fill=color, outline=""
            )

        self.canvas.create_oval(
            centro_x - r_concreto, centro_y - r_concreto,
            centro_x + r_concreto, centro_y + r_concreto,
            fill="", outline=COR_TEXT_DARK, width=3
        )

        self.canvas.create_oval(
            centro_x - r_estribo, centro_y - r_estribo,
            centro_x + r_estribo, centro_y + r_estribo,
            outline=COR_ESTRIBO, width=3, dash=(8, 4)
        )

        if e.longitudinal:
            n = e.longitudinal[0]['n']
            phi_mm = e.longitudinal[0]['phi']
            r_barra_px = max(5, (phi_mm / 10) * escala * 2)
            r_pos = r_estribo - r_barra_px - 5

            angle_step = 360 / n
            for i in range(n):
                rad = math.radians(i * angle_step - 90)
                bx = centro_x + r_pos * math.cos(rad)
                by = centro_y + r_pos * math.sin(rad)

                self.canvas.create_oval(
                    bx - r_barra_px + 2, by - r_barra_px + 2,
                    bx + r_barra_px + 2, by + r_barra_px + 2,
                    fill=COR_ACO_SOMBRA, outline=""
                )

                self.canvas.create_oval(
                    bx - r_barra_px, by - r_barra_px,
                    bx + r_barra_px, by + r_barra_px,
                    fill=COR_ACO, outline="white", width=2
                )

        self.canvas.create_line(
            centro_x - r_concreto - 30, centro_y,
            centro_x + r_concreto + 30, centro_y,
            fill=COR_TEXT_LIGHT, width=1.5,
            arrow=tk.BOTH
        )

        # Cota acima da seção, para não cruzar as barras longitudinais
        self.canvas.create_text(
            centro_x, centro_y - r_concreto - 22,
            text=f"Ø {e.d_fuste_cm:.0f} cm",
            font=fonte_mono(11, "bold"),
            fill=COR_TEXT_DARK
        )

    def desenhar_lateral(self):
        e = self.estaca_atual
        eh_helice = (e.tipo == "Hélice Contínua")

        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()

        self.canvas.create_text(
            w/2, 30,
            text=f"VISTA LATERAL - {e.nome}",
            font=fonte(14, "bold"),
            fill=COR_HEADER
        )

        centro_x = w / 2
        y_top = 80
        y_bottom = h - 80

        altura_disp = y_bottom - y_top
        escala_h = altura_disp / e.l_fuste
        largura = e.d_fuste_cm * 0.8

        x_esq = centro_x - largura/2
        x_dir = centro_x + largura/2

        self.canvas.create_rectangle(
            x_esq + 3, y_top + 3, x_dir + 3, y_bottom + 3,
            fill=COR_CONCRETO_SOMBRA, outline=""
        )

        self.canvas.create_rectangle(
            x_esq, y_top, x_dir, y_bottom,
            fill=COR_CONCRETO, outline=COR_TEXT_DARK, width=3
        )

        self.desenhar_linha_corte_melhorada(x_esq, x_dir, y_top)

        if eh_helice:
            h_ponta = 50
            y_ponta = y_bottom + h_ponta

            pts = [x_esq, y_bottom, x_dir, y_bottom, centro_x, y_ponta]
            self.canvas.create_polygon(pts, fill=COR_CONCRETO_PONTA, outline=COR_TEXT_DARK, width=3)
        else:
            self.desenhar_linha_corte_melhorada(x_esq, x_dir, y_bottom)

        y_arm_fim = y_top + (e.l_arm * escala_h)

        margem_arm = 8
        self.canvas.create_line(
            x_esq + margem_arm, y_top + 10,
            x_esq + margem_arm, y_arm_fim,
            fill=COR_ACO, width=5
        )

        self.canvas.create_line(
            x_dir - margem_arm, y_top + 10,
            x_dir - margem_arm, y_arm_fim,
            fill=COR_ACO, width=5
        )

        if e.transversal:
            esp_px = max(15, e.transversal['s'] * escala_h)
            y_curr = y_top + 25

            while y_curr < y_arm_fim - 10:
                if e.transversal['tipo'] == 'Helicoidal':
                    self.canvas.create_line(
                        x_esq + margem_arm, y_curr,
                        x_dir - margem_arm, y_curr + esp_px * 0.6,
                        fill=COR_ESTRIBO, width=3, smooth=True
                    )
                else:
                    self.canvas.create_line(
                        x_esq + margem_arm, y_curr,
                        x_dir - margem_arm, y_curr,
                        fill=COR_ESTRIBO, width=3
                    )
                y_curr += esp_px

        self.canvas.create_line(
            x_esq - 40, y_top,
            x_esq - 40, y_bottom,
            fill=COR_ACCENT, width=2,
            arrow=tk.BOTH
        )

        self.canvas.create_text(
            x_esq - 50, (y_top + y_bottom)/2,
            text=f"L = {e.l_fuste:.2f} m",
            anchor="e",
            font=fonte_mono(10, "bold"),
            fill=COR_ACCENT
        )

    def desenhar_detalhes_construtivos(self):
        e = self.estaca_atual
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()

        self.canvas.create_text(
            w/2, 30,
            text=f"DETALHES CONSTRUTIVOS - {e.nome}",
            font=fonte(14, "bold"),
            fill=COR_HEADER
        )

        y_base = 80
        x_base = w * 0.25

        self.canvas.create_text(
            x_base, y_base,
            text="DETALHE DA CABEÇA DA ARMAÇÃO",
            font=fonte(11, "bold"),
            fill=COR_HEADER
        )

        ret_w = 100
        ret_h = 150

        self.canvas.create_rectangle(
            x_base - ret_w/2, y_base + 30,
            x_base + ret_w/2, y_base + 30 + ret_h,
            fill=COR_CONCRETO, outline=COR_TEXT_DARK, width=2
        )

        n_barras = e.longitudinal[0]['n'] if e.longitudinal else 4
        espaco = ret_w / (n_barras + 1)

        for i in range(n_barras):
            x_barra = x_base - ret_w/2 + espaco * (i + 1)
            self.canvas.create_line(
                x_barra, y_base + 30,
                x_barra, y_base + 10,
                fill=COR_ACO, width=4
            )

        self.canvas.create_line(
            x_base - ret_w/2 - 5, y_base + 40,
            x_base + ret_w/2 + 5, y_base + 40,
            fill=COR_ESTRIBO, width=4
        )

        if e.longitudinal:
            phi = e.longitudinal[0]['phi']
            self.canvas.create_text(
                x_base + ret_w/2 + 15, y_base + 50,
                text=f"N1: Ø {phi} mm",
                anchor="w",
                font=fonte_mono(9),
                fill=COR_ACCENT
            )

        if e.transversal:
            self.canvas.create_text(
                x_base + ret_w/2 + 15, y_base + 70,
                text=f"N2: Ø {e.transversal['phi']} mm",
                anchor="w",
                font=fonte_mono(9),
                fill=COR_ACCENT
            )

        x_base2 = w * 0.7
        y_base2 = y_base

        if e.transversal and e.transversal['tipo'] == 'Helicoidal':
            self.canvas.create_text(
                x_base2, y_base2,
                text="DETALHE ESPIRAL N2",
                font=fonte(11, "bold"),
                fill=COR_HEADER
            )

            raio = 40
            centro_y_esp = y_base2 + 100

            for volta in range(5):
                y_ini = centro_y_esp + volta * 25
                self.canvas.create_arc(
                    x_base2 - raio, y_ini,
                    x_base2 + raio, y_ini + 50,
                    start=0, extent=180,
                    outline=COR_ESTRIBO, width=3,
                    style=tk.ARC
                )

                self.canvas.create_arc(
                    x_base2 - raio, y_ini + 25,
                    x_base2 + raio, y_ini + 75,
                    start=180, extent=180,
                    outline=COR_ESTRIBO, width=3,
                    style=tk.ARC
                )

            self.canvas.create_text(
                x_base2 + raio + 15, centro_y_esp + 60,
                text=f"Passo:\n{e.transversal['s_cm']} cm",
                anchor="w",
                font=fonte_mono(9),
                fill=COR_TEXT_DARK,
                justify="left"
            )
        else:
            self.canvas.create_text(
                x_base2, y_base2,
                text="DETALHE ESTRIBO ANELAR N2",
                font=fonte(11, "bold"),
                fill=COR_HEADER
            )

            raio = 50
            centro_y_est = y_base2 + 100

            self.canvas.create_oval(
                x_base2 - raio, centro_y_est - raio,
                x_base2 + raio, centro_y_est + raio,
                outline=COR_ESTRIBO, width=4
            )

            self.canvas.create_line(
                x_base2 + raio, centro_y_est,
                x_base2 + raio + 15, centro_y_est,
                x_base2 + raio + 15, centro_y_est - 10,
                fill=COR_ESTRIBO, width=4
            )

            if e.transversal:
                self.canvas.create_text(
                    x_base2, centro_y_est + raio + 20,
                    text=f"Ø {e.transversal['phi']} mm\nEspaçamento: {e.transversal['s_cm']} cm",
                    font=fonte_mono(9),
                    fill=COR_TEXT_DARK,
                    justify="center"
                )

        y_base3 = h - 180
        x_base3 = w / 2

        self.canvas.create_text(
            x_base3, y_base3,
            text="DETALHE DE TRANSPASSE",
            font=fonte(11, "bold"),
            fill=COR_HEADER
        )

        comp_transp = 120

        self.canvas.create_line(
            x_base3 - comp_transp, y_base3 + 40,
            x_base3 + 20, y_base3 + 40,
            fill=COR_ACO, width=6
        )

        self.canvas.create_line(
            x_base3 - 20, y_base3 + 50,
            x_base3 + comp_transp, y_base3 + 50,
            fill=COR_ACO, width=6
        )

        self.canvas.create_line(
            x_base3 - 20, y_base3 + 70,
            x_base3 + 20, y_base3 + 70,
            fill=COR_ACCENT, width=2,
            arrow=tk.BOTH
        )

        self.canvas.create_text(
            x_base3, y_base3 + 85,
            text="Transpasse ≥ 0,50 m",
            font=fonte_mono(9, "bold"),
            fill=COR_ACCENT
        )

    def desenhar_linha_corte_melhorada(self, x1, x2, y):
        meio = (x1 + x2) / 2
        desloc = 8

        pts = [
            x1, y + 1,
            meio - 4, y + 1,
            meio, (y + desloc + 1) if y < 200 else (y - desloc + 1),
            meio + 4, y + 1,
            x2, y + 1
        ]
        self.canvas.create_line(pts, fill=COR_TEXTO_SUTIL, width=5, smooth=True)

        pts = [
            x1, y,
            meio - 4, y,
            meio, (y + desloc) if y < 200 else (y - desloc),
            meio + 4, y,
            x2, y
        ]
        self.canvas.create_line(pts, fill="white", width=5, smooth=True)
        self.canvas.create_line(pts, fill=COR_TEXT_DARK, width=2, smooth=True)
