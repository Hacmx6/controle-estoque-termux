# Controle de Estoque para Pequenos Comércios

Automação em Python para mercadinhos e pequenos comércios, feita para rodar direto no celular com Termux, em **um único arquivo** e usando só a biblioteca padrão do Python — sem instalar nada.

> **Aviso:** os produtos, preços e quantidades do script são **dados fictícios de demonstração**. Para usar num comércio real, basta trocar a lista `PRODUTOS` no topo do arquivo pelos produtos da loja.

## O que faz

- Lista produtos com **estoque baixo** (quantidade abaixo do mínimo) para comprar
- Alerta produtos **vencendo em até 15 dias**, contados da data de hoje
- Calcula o **valor em estoque** (preço de compra) e o **lucro potencial** do estoque atual
- Gera uma **mensagem pronta para WhatsApp** (com formatação de negrito) salva em `mensagens_whatsapp.txt`, na mesma pasta do script

## Como rodar no Termux (Android)

```bash
pkg install python
python3 demo_estoque_termux.py
```

Também roda em qualquer computador com Python 3:

```bash
python3 demo_estoque_termux.py
```

## Exemplo de saída

```
Mercadinho AdrianoG — controle de estoque em 13/12/2026

ESTOQUE BAIXO (comprar):
  - Arroz 5kg: 18 un. (mínimo 20)
  - Feijao carioca 1kg: 7 un. (mínimo 15)
  - Cafe torrado 500g: 4 un. (mínimo 10)
  ...

Valor em estoque (preço de compra): R$ 1.192,30
Lucro potencial do estoque atual: R$ 467,10

Mensagem pronta salva em mensagens_whatsapp.txt
```

## Como adaptar para uma loja real

Edite a lista `PRODUTOS` no topo de `demo_estoque_termux.py`. Cada item é:

```python
# produto, quantidade, estoque mínimo, preço de compra, preço de venda, validade
("Arroz 5kg", 18, 20, 18.90, 24.90, "2027-03-15"),
```

O prazo de alerta de validade pode ser ajustado em `PRAZO_VALIDADE_DIAS` (padrão: 15).

## Tecnologias

- Python 3 (somente biblioteca padrão: `datetime`, `pathlib`)
- Termux no Android como ambiente principal

## Autor

Marcelo ([@Hacmx6](https://github.com/Hacmx6)) — automação em Python para pequenos comércios.
