#!/usr/bin/env python3
"""Demo de controle de estoque em UM arquivo — feita para rodar no Termux.

Uso:
    python3 demo_estoque_termux.py

Sem instalar nada (só biblioteca padrão) e sem arquivo CSV separado:
os 12 produtos de exemplo já vêm dentro do script. Mostra estoque
baixo, produtos vencendo em até 15 dias (contados da data de hoje),
valor em estoque e lucro potencial, e salva a mensagem pronta de
WhatsApp em mensagens_whatsapp.txt, na mesma pasta.

Os dados são FICTÍCIOS, de demonstração — não são dados reais do
Mercadinho AdrianoG. Para um cliente real, troque a lista PRODUTOS
pelos produtos da loja.
"""
from datetime import date
from pathlib import Path

# produto, quantidade, estoque mínimo, preço de compra, preço de venda, validade
PRODUTOS = [
    ("Arroz 5kg", 18, 20, 18.90, 24.90, "2027-03-15"),
    ("Feijao carioca 1kg", 7, 15, 6.50, 8.99, "2027-02-10"),
    ("Oleo de soja 900ml", 25, 12, 7.20, 9.49, "2027-06-30"),
    ("Acucar refinado 1kg", 9, 15, 4.10, 5.99, "2027-05-20"),
    ("Cafe torrado 500g", 4, 10, 12.80, 17.90, "2026-12-20"),
    ("Leite UHT integral 1L", 30, 20, 4.60, 6.49, "2026-12-18"),
    ("Macarrao espaguete 500g", 22, 10, 3.20, 4.99, "2027-04-05"),
    ("Farinha de trigo 1kg", 6, 12, 4.80, 6.99, "2027-01-25"),
    ("Biscoito cream cracker 400g", 14, 10, 5.10, 7.49, "2027-01-10"),
    ("Refrigerante cola 2L", 11, 8, 7.90, 10.99, "2027-03-01"),
    ("Sabao em po 1kg", 5, 8, 9.40, 13.90, "2027-08-15"),
    ("Papel higienico 4 rolos", 16, 10, 6.00, 8.99, "2028-01-01"),
]
PRAZO_VALIDADE_DIAS = 15


def dinheiro(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def main():
    hoje = date.today()
    baixo, vencendo = [], []
    valor_total = lucro_total = 0.0
    for nome, qtd, minimo, compra, venda, validade_txt in PRODUTOS:
        validade = date.fromisoformat(validade_txt)
        valor_total += qtd * compra
        lucro_total += qtd * (venda - compra)
        if qtd < minimo:
            baixo.append((nome, qtd, minimo))
        dias = (validade - hoje).days
        if 0 <= dias <= PRAZO_VALIDADE_DIAS:
            vencendo.append((nome, qtd, validade, dias))

    print(f"Mercadinho AdrianoG — controle de estoque em {hoje:%d/%m/%Y}\n")
    print("ESTOQUE BAIXO (comprar):")
    for nome, qtd, minimo in baixo:
        print(f"  - {nome}: {qtd} un. (mínimo {minimo})")
    print("\nVENCENDO EM ATÉ 15 DIAS:")
    for nome, qtd, validade, dias in vencendo:
        print(f"  - {nome}: {qtd} un., vence em {validade:%d/%m/%Y} ({dias} dias)")
    print(f"\nValor em estoque (preço de compra): {dinheiro(valor_total)}")
    print(f"Lucro potencial do estoque atual: {dinheiro(lucro_total)}")

    linhas = ["*Mercadinho AdrianoG — alertas de estoque*\n"]
    if baixo:
        linhas.append("*Estoque baixo, precisa comprar:*")
        linhas += [f"- {n}: {q} un. (mínimo {m})" for n, q, m in baixo]
    if vencendo:
        linhas.append("\n*Vencendo nos próximos 15 dias:*")
        linhas += [f"- {n}: {q} un., vence {v:%d/%m/%Y} (em {d} dias)"
                   for n, q, v, d in vencendo]
    linhas.append(f"\nValor em estoque: {dinheiro(valor_total)}")
    saida = Path(__file__).with_name("mensagens_whatsapp.txt")
    saida.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"\nMensagem pronta salva em {saida.name}")


if __name__ == "__main__":
    main()
