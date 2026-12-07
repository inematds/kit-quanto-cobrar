# Prompt: montar a proposta com IA, sem inventar números

Cole o prompt abaixo no ChatGPT, no Claude ou em outro assistente de IA. Preencha os campos com o que o cliente respondeu e com a saída da calculadora. **A IA organiza e escreve; os números vêm de você.**

Antes de usar, rode a calculadora:

```bash
python3 calculadora/calcula.py --salario <salário> --encargos <%> --horas-semana <h> --pessoas <n> \
  --automatiza <%> --custo-ferramenta <R$> --minhas-horas <h> --minha-hora <R$>
```

e cole a saída inteira no campo `SAÍDA DA CALCULADORA`.

---

```text
Você vai montar uma proposta comercial de uma página para um serviço de automação com IA.

REGRAS (siga todas):
1. Use SOMENTE os números que estão em "SAÍDA DA CALCULADORA" e em "RESPOSTAS DO CLIENTE".
   Não invente salário, preço de mercado, porcentagem, prazo ou resultado.
2. Se faltar um número de que a proposta precisa, NÃO estime: escreva [FALTA: o que falta]
   e liste no fim as perguntas que eu devo fazer ao cliente.
3. Não prometa resultado que não está em "O QUE VOU ENTREGAR". Use "estimado" para economia.
4. Escreva em português claro, para um dono de pequeno negócio, sem jargão técnico.
   Se precisar de um termo técnico, explique em uma frase.
5. Separe manutenção (consertar o que foi entregue) de melhoria (coisa nova, cobrada à parte).
6. Nenhuma frase pede desculpa pelo preço nem oferece desconto.

RESPOSTAS DO CLIENTE:
- Empresa e ramo: <...>
- Quem decide: <...>
- A dor, nas palavras do cliente: <...>
- A tarefa manual: <o que fazem, quem faz, quantas horas por semana, quantas pessoas>
- O que já tentaram: <...>
- Prazo que o cliente precisa: <...>

O QUE VOU ENTREGAR:
- <entrega 1>
- <entrega 2>
- O que NÃO vou fazer: <...>
- Treinamento: <...> · Período de ajustes: <dias>

SAÍDA DA CALCULADORA:
<cole aqui a saída inteira de calcula.py>

MINHAS ESCOLHAS DE PREÇO:
- Opção A: <faixa da calculadora ou valor seu> · Opção B: <...> · Opção C: <...>
- Forma de pagamento: <...>

ENTREGUE, nesta ordem:
1. A proposta no formato:
   1. O que ouvimos (2 linhas, com as palavras do cliente)
   2. Quanto isso custa hoje (horas por mês, custo mensal e anual, de onde saiu o número)
   3. O que muda (a entrega em uma frase, a economia estimada, a meta)
   4. Três formas de trabalhar juntos (tabela: o que inclui, implantação, mensalidade, prazo, retorno)
   5. O que não está incluído
   6. Riscos (o que pode não funcionar e o que o cliente precisa fazer)
   7. Pagamento e prazo
   8. Próximo passo (tarefa do cliente com data)
2. A frase do preço para eu dizer em voz alta, em até 15 segundos, sem pedir desculpa.
3. Uma tabela "Número na proposta | De onde veio" com TODOS os números que você usou.
   Qualquer número sem origem nos meus dados deve ser apagado da proposta.
4. A lista de [FALTA] e as perguntas para o cliente.
```

---

## Como conferir a resposta

1. Abra a tabela "Número na proposta | De onde veio". Todo número tem de bater com a calculadora ou com as respostas do cliente.
2. Procure números que não estão na tabela (porcentagem de "aumento de vendas", "padrão do mercado", prazo de retorno diferente do calculado). Apague.
3. Confira se a mensalidade diz o que cobre (manutenção) e o que não cobre (melhoria).
4. Leia a frase do preço em voz alta. Se tiver "só", "apenas", "promoção" ou "se ficar caro", peça outra.
