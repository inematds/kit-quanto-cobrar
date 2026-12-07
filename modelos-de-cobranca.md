# Modelos de cobrança

Cinco jeitos de cobrar por automação e IA. Nenhum é o certo para todo caso: escolha pelo tipo de entrega e pelo que o cliente consegue aprovar.

Antes de escolher, faça a conta do valor com a [calculadora](calculadora/). O modelo de cobrança diz **como** o cliente paga; a conta diz **quanto** faz sentido.

## Resumo em uma tabela

| Modelo | Quando usar | O risco principal |
|---|---|---|
| 1. Valor único | Entrega fechada, que funciona sozinha depois de pronta | Escopo aberto: o "só mais uma coisinha" sem fim |
| 2. Implantação + mensalidade | Automação que depende de ferramentas, contas e ajustes contínuos | Mensalidade que vira projeto novo pelo preço de suporte |
| 3. Manutenção | Algo já entregue (por você ou por outro) que precisa continuar funcionando | Confundir manutenção com melhoria |
| 4. Pacote de horas de suporte | Cliente com pedidos pequenos e imprevisíveis | Horas que vencem e viram briga, ou horas que nunca acabam |
| 5. Assinatura de produto pronto | A mesma solução serve para muitos clientes parecidos | Construir um produto antes de ter vendido o serviço |

---

## 1. Valor único

**O que é:** um preço fechado por uma entrega definida. O cliente paga (à vista ou em parcelas combinadas) e recebe o que está no escopo.

**Quando usar:**
- a entrega funciona sozinha depois de pronta (uma planilha automatizada, um fluxo simples, um treinamento);
- o cliente prefere aprovar um número só;
- é o seu primeiro cliente e você quer um caso para mostrar.

**Prós:** fácil de explicar e de aprovar; o cliente sabe quanto vai gastar.

**Contras:** o dinheiro acaba quando a entrega acaba; se você estimar mal as horas, o prejuízo é seu.

**Armadilhas:**
- **Escopo aberto.** "Automatizar o atendimento" não é escopo. "Responder as 5 perguntas mais comuns no WhatsApp, com transferência para uma pessoa nas outras" é. Use o [`proposta/escopo.md`](proposta/escopo.md).
- **Ajustes sem fim.** Combine um período de ajustes com data para acabar (ex.: 15 dias depois da entrega). Depois disso, é manutenção ou melhoria.
- **Pagamento 100% no fim.** Peça uma parte no início (ex.: metade para começar, metade na entrega). Se o cliente sumir, você não trabalhou de graça.

## 2. Implantação + mensalidade

**O que é:** um valor para montar (implantação) e um valor mensal para manter rodando.

**Quando usar:**
- a automação depende de contas, ferramentas e integrações que mudam (WhatsApp, sistemas de agenda, planilhas na nuvem);
- alguém precisa olhar se continua funcionando;
- o cliente ganha todo mês, então faz sentido pagar todo mês.

**Prós:** receita previsível para você; o cliente não fica sozinho quando algo quebrar.

**Contras:** cliente com mensalidade espera atenção todo mês; você precisa de um jeito de saber que algo parou antes do cliente.

**Armadilhas:**
- **Mensalidade sem limite.** Escreva o que a mensalidade cobre (manutenção) e o que não cobre (melhoria). Veja o modelo 3.
- **Custo da ferramenta escondido.** Se as ferramentas são pagas pelo cliente, diga isso na proposta e na calculadora (`--custo-ferramenta`). Se são pagas por você, elas entram no seu preço.
- **Saturação.** No primeiro mês o cliente fica encantado; no segundo aquilo virou o normal; no terceiro ele pergunta o que você fez ultimamente. Mostre no mês 2 o que vem no mês 5.

## 3. Manutenção

**O que é:** um valor mensal fixo para manter funcionando o que já foi entregue.

**Manutenção não é melhoria.** É a separação que mais evita briga:

| Manutenção (está na mensalidade) | Melhoria (é cobrada à parte) |
|---|---|
| O que já foi entregue parou de funcionar e você conserta | Coisa nova: outra pergunta, outra tela, outro sistema |
| A ferramenta mudou e você ajusta para continuar igual | Mudança de escopo pedida pelo cliente |
| Conferência periódica de que está rodando | Mudança que o cliente fez por conta e quebrou o fluxo |

**Como cobrar a melhoria:** uma cota de horas inclusa na mensalidade (ex.: 2 horas por mês) e o que passar disso cobrado à parte, ou um orçamento separado para cada pedido.

**Armadilha:** aceitar "é rapidinho" toda semana. Anote cada pedido de melhoria e as horas gastas; no fim do mês, mostre a lista ao cliente.

## 4. Pacote de horas de suporte

**O que é:** o cliente compra um bloco de horas (ex.: 10 horas) e usa quando precisar.

**Quando usar:**
- pedidos pequenos e imprevisíveis;
- cliente que já tem a automação e só quer alguém de confiança à disposição;
- complemento de um valor único, depois que o período de ajustes acabou.

**Prós:** você recebe antes; o cliente vê exatamente no que gastou.

**Contras:** cobrar por hora tem teto: quanto mais rápido você fica, menos ganha.

**Armadilhas:**
- **Horas que vencem sem aviso.** Escreva a validade (ex.: 3 meses) e avise quando faltar pouco.
- **Hora picada.** Defina a menor fração cobrada (ex.: 30 minutos).
- **Relatório ausente.** Mande, a cada uso, o que foi feito e quanto sobrou. Sem isso, a conta vira opinião.

## 5. Assinatura de produto pronto

**O que é:** a mesma solução, montada uma vez, oferecida a vários clientes por um valor mensal.

**Quando usar:**
- você já entregou a mesma automação para três ou mais clientes do mesmo tipo (ex.: clínicas);
- a configuração de um cliente novo leva horas, não semanas.

**Prós:** a receita cresce sem crescer as suas horas na mesma proporção.

**Contras:** suporte para muitos ao mesmo tempo; você passa a responder por um produto, com atualizações.

**Armadilhas:**
- **Produto antes do serviço.** Primeiro venda como serviço e aprenda com os primeiros clientes. Produto feito sem cliente costuma resolver o problema errado.
- **Preço de assinatura para projeto sob medida.** Se cada cliente pede uma versão diferente, não é produto: volte ao modelo 2.

---

## Três cuidados que valem para todos

1. **Preço é teste.** Proponha um número firme, mantenha o mesmo número por umas dez propostas e ajuste um degrau por vez. "Não" é informação, não veredito sobre você.
2. **Desconto não abre conversa.** Se o cliente acha caro, reduza o escopo, não o preço do mesmo escopo.
3. **Tudo por escrito.** O que está incluso, o que não está, prazo, forma de pagamento e período de ajustes. Os modelos estão em [`proposta/`](proposta/).

Para aprofundar, de graça: aula [Preço é teste](https://inematds.github.io/formacao-vendas-ia-primeiro-cliente-v72/aulas/preco/) (Vendas com IA 4) e aula [Solução e preço que escala](https://inematds.github.io/formacao-vendas-ia-consultoria-v72/aulas/solucao-preco/) (Vendas com IA 2).
