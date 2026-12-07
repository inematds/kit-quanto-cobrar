# Exemplos medidos (EXEMPLOS, não clientes reais)

> **Os dois cenários abaixo são exemplos montados para mostrar a calculadora funcionando. Não são clientes reais.** Salário, encargos, horas e custo de ferramenta são valores de exemplo, não dados de mercado. Troque pelos números do seu cliente.

O que é real aqui é a saída: o `calculadora/calcula.py` foi rodado em **06/12/2026** com estas entradas, e a saída completa está gravada em [`exemplos/saida-clinica-whatsapp.txt`](exemplos/saida-clinica-whatsapp.txt) e [`exemplos/saida-escritorio-notas.txt`](exemplos/saida-escritorio-notas.txt). A planilha `calculadora/custo-da-tarefa.csv`, recalculada no LibreOffice com as entradas do exemplo 1, deu os mesmos números.

---

## Exemplo 1 — recepção de clínica que responde WhatsApp

**Situação (exemplo):** duas recepcionistas passam boa parte do dia respondendo no WhatsApp as mesmas perguntas (horário, convênio, endereço, preparo de exame, marcação). A automação responde as mais comuns e passa o resto para a recepção.

**Comando:**

```bash
python3 calculadora/calcula.py --salario 2200 --encargos 70 --horas-semana 25 --pessoas 2 \
  --automatiza 60 --custo-ferramenta 300 --minhas-horas 40 --minha-hora 80
```

| Entrada (exemplo) | Valor |
|---|---|
| Salário mensal | R$ 2.200,00 (220 h/mês no contrato) |
| Encargos | 70% |
| Horas por semana na tarefa (por pessoa) | 25 |
| Pessoas | 2 |
| Parte que a automação tira | 60% |
| Custo mensal da ferramenta | R$ 300,00 |
| Suas horas para implantar | 40 |
| Sua hora | R$ 80,00 |

| Saída | Valor |
|---|---|
| Hora com encargos | R$ 17,00 |
| Horas por mês gastas na tarefa | 216,7 h |
| **Custo mensal da tarefa manual** | **R$ 3.683,33** |
| **Custo anual da tarefa manual** | **R$ 44.200,00** |
| Economia bruta por mês | R$ 2.210,00 |
| **Economia líquida por mês** (já sem a ferramenta) | **R$ 1.910,00** |
| Economia líquida por ano | R$ 22.920,00 |

| Faixa | Implantação | Mensalidade | Retorno do cliente | Sua margem |
|---|---|---|---|---|
| Conservadora (2 meses · 10%) | R$ 3.820,00 | R$ 191,00 | 2,2 meses | 16,2% ⚠ abaixo do piso |
| Provável (4 meses · 15%) | R$ 7.640,00 | R$ 286,50 | 4,7 meses | 58,1% |
| Agressiva (6 meses · 20%) | R$ 11.460,00 | R$ 382,00 | 7,5 meses | 72,1% |

Seu custo de implantação: R$ 3.200,00 · piso com margem de 35%: **R$ 4.923,08**.

**O que este exemplo ensina:** a faixa conservadora parece "segura", mas fica **abaixo do seu piso**: você trabalharia 40 horas para sobrar 16%. Aqui, o número de partida é a faixa provável, ou um escopo menor que caiba na conservadora.

---

## Exemplo 2 — escritório que digita notas

**Situação (exemplo):** três pessoas de um escritório digitam à mão dados de notas e comprovantes numa planilha. A automação lê o documento e preenche a planilha; uma pessoa só confere.

**Comando:**

```bash
python3 calculadora/calcula.py --salario 2800 --encargos 70 --horas-semana 12 --pessoas 3 \
  --automatiza 80 --custo-ferramenta 150 --minhas-horas 30 --minha-hora 80
```

| Entrada (exemplo) | Valor |
|---|---|
| Salário mensal | R$ 2.800,00 (220 h/mês no contrato) |
| Encargos | 70% |
| Horas por semana na tarefa (por pessoa) | 12 |
| Pessoas | 3 |
| Parte que a automação tira | 80% |
| Custo mensal da ferramenta | R$ 150,00 |
| Suas horas para implantar | 30 |
| Sua hora | R$ 80,00 |

| Saída | Valor |
|---|---|
| Hora com encargos | R$ 21,64 |
| Horas por mês gastas na tarefa | 156,0 h |
| **Custo mensal da tarefa manual** | **R$ 3.375,27** |
| **Custo anual da tarefa manual** | **R$ 40.503,27** |
| Economia bruta por mês | R$ 2.700,22 |
| **Economia líquida por mês** (já sem a ferramenta) | **R$ 2.550,22** |
| Economia líquida por ano | R$ 30.602,62 |

| Faixa | Implantação | Mensalidade | Retorno do cliente | Sua margem |
|---|---|---|---|---|
| Conservadora (2 meses · 10%) | R$ 5.100,44 | R$ 255,02 | 2,2 meses | 52,9% |
| Provável (4 meses · 15%) | R$ 10.200,87 | R$ 382,53 | 4,7 meses | 76,5% |
| Agressiva (6 meses · 20%) | R$ 15.301,31 | R$ 510,04 | 7,5 meses | 84,3% |

Seu custo de implantação: R$ 2.400,00 · piso com margem de 35%: **R$ 3.692,31**.

**O que este exemplo ensina:** com menos horas por pessoa, mas uma parte maior automatizada e uma ferramenta mais barata, a economia líquida passa a da clínica. As três faixas ficam acima do piso; para um primeiro cliente sem caso parecido, comece pela conservadora ou pela provável e teste.

---

## Como ler as faixas

- **Implantação = N meses de economia líquida.** Conservadora = 2, provável = 4, agressiva = 6. O cliente recupera o que pagou com a própria economia.
- **Mensalidade = % da economia líquida.** 10%, 15% e 20%. Cobre manutenção; melhoria é à parte.
- **Retorno do cliente** = implantação ÷ (economia − mensalidade).
- **Piso** = suas horas × sua hora ÷ 0,65 (margem de 35%). Faixa abaixo do piso não vale para você, por mais que o cliente goste.
- Os multiplicadores (2/4/6 meses, 10/15/20%) são **escolhas do kit para dar um ponto de partida**, não regra de mercado. Mude no código (`FAIXAS_PADRAO`) ou na planilha se o seu teste mostrar outra coisa.
- A agressiva pede prova: um caso parecido entregue e um depoimento.
