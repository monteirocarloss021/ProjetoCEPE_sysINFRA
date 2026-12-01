"""Modelo de domínio: uma estaca e o detalhamento de sua armadura (N1 a N5)."""


class Estaca:
    """Estaca de fundação com geometria e níveis de armadura N1 a N5."""

    def __init__(self, nome, tipo, qtd, d_fuste_cm, l_fuste_m, l_arm_m, cobrimento_cm, arranque_m=0.0):
        self.nome = nome
        self.tipo = tipo
        self.qtd = int(qtd) if qtd else 1
        self.d_fuste_cm = float(d_fuste_cm)
        self.d_fuste = self.d_fuste_cm / 100.0
        self.l_fuste = float(l_fuste_m)
        self.l_arm = float(l_arm_m)
        self.arranque = float(arranque_m) if arranque_m else 0.0
        self.cobrimento_cm = float(cobrimento_cm)
        self.cobrimento = self.cobrimento_cm / 100.0
        self.longitudinal = []
        self.transversal = None
        self.enrijecedor = None
        self.n4 = None
        self.n5 = None

    def add_longitudinal(self, qtd_barras, diametro_mm):
        if qtd_barras and diametro_mm:
            self.longitudinal.append({'n': int(qtd_barras), 'phi': float(diametro_mm)})

    def set_transversal(self, tipo_transv, diametro_mm, espacamento_cm):
        if diametro_mm and espacamento_cm:
            self.transversal = {
                'tipo': tipo_transv,
                'phi': float(diametro_mm),
                's_cm': float(espacamento_cm),
                's': float(espacamento_cm) / 100.0
            }

    def set_enrijecedor(self, diametro_mm, espacamento_m):
        if diametro_mm and espacamento_m:
            self.enrijecedor = {
                'phi': float(diametro_mm),
                's_m': float(espacamento_m)
            }

    def set_n4(self, espacamento_m, quantidade, comprimento_m, phi):
        try:
            if espacamento_m and quantidade and comprimento_m and phi:
                self.n4 = {
                    'espacamento_m': float(espacamento_m),
                    'quantidade': int(quantidade),
                    'comprimento_m': float(comprimento_m),
                    'phi': float(phi)
                }
        except (ValueError, TypeError):
            pass

    def set_n5(self, quantidade, comprimento_m, phi):
        try:
            if quantidade and comprimento_m and phi:
                self.n5 = {
                    'quantidade': int(quantidade),
                    'comprimento_m': float(comprimento_m),
                    'phi': float(phi)
                }
        except (ValueError, TypeError):
            pass

    @property
    def d_arm(self):
        return self.d_fuste - (2 * self.cobrimento)
