from datetime import datetime
from modelo.excecoes import ValorInvalidoError, ReservaVaziaError


class ItemReserva:
    def __init__(self, passeio, pessoas):
        self.passeio = passeio
        self.pessoas = pessoas
        # Valida quantidade e lotação do passeio.
        passeio.calcular_valor(pessoas)

    def subtotal(self):
        return self.passeio.calcular_valor(self.pessoas)

    def __str__(self):
        return f"{self.passeio.get_nome()} - {self.pessoas} pessoa(s) - R$ {self.subtotal():.2f}"


class Reserva:
    FORMAS_PAGAMENTO = ("Pix", "Dinheiro", "Cartão")

    def __init__(self, numero, data, responsavel):
        self.numero = numero
        self.data = data
        self.responsavel = responsavel
        self.forma_pagamento = self.FORMAS_PAGAMENTO[0]
        self.itens = []

    def adicionar_item(self, p, pessoas):
        self.itens.append(ItemReserva(p, pessoas))

    def remover_item(self, posicao):
        if 0 <= posicao < len(self.itens):
            self.itens.pop(posicao)

    def definir_pagamento(self, forma):
        if forma not in self.FORMAS_PAGAMENTO:
            raise ValorInvalidoError(forma)
        self.forma_pagamento = forma

    def total_bruto(self):
        total = 0
        for item in self.itens:
            total += item.subtotal()
        return total

    def desconto(self):
        if self.forma_pagamento == "Pix":
            return self.total_bruto() * 0.05
        return 0

    def total(self):
        return self.total_bruto() - self.desconto()

    def para_linha(self):
        return (
            f"{self.numero};{self.data};{self.responsavel};"
            f"{self.forma_pagamento};{self.total():.2f};{len(self.itens)}"
        )
