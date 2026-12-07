# Kit Quanto Cobrar

[![Kit Quanto Cobrar](guia/assets/banner.jpg)](https://inematds.github.io/kit-quanto-cobrar/guia/)

**Saiba quanto cobrar por uma automação com IA a partir de uma conta que o seu cliente entende: quanto a tarefa manual custa hoje e quanto ele economiza.** Kit grátis do INEMA, com calculadora (planilha e script), modelos de cobrança, proposta de uma página e um prompt que monta a proposta sem inventar números.

🎬 Vídeo: https://www.youtube.com/watch?v=jwpeuqQN2Jk

📖 Guia: https://inematds.github.io/kit-quanto-cobrar/guia/

🇧🇷 Português · [🇺🇸 English](README.en.md) · [🇪🇸 Español](README.es.md)

## Para quem é

Para quem está começando a vender automação e IA: freelancer, consultor iniciante, pequena agência. Não precisa ser programador. Se você sabe abrir uma planilha, consegue usar o kit.

## O que tem no kit

| Arquivo | Para que serve |
|---|---|
| [`calculadora/custo-da-tarefa.csv`](calculadora/custo-da-tarefa.csv) | planilha com fórmulas: você troca as entradas e ela calcula o custo da tarefa, a economia e 3 faixas de preço |
| [`calculadora/calcula.py`](calculadora/calcula.py) | a mesma conta em Python puro, sem instalar nada; `--teste` confere as fórmulas |
| [`modelos-de-cobranca.md`](modelos-de-cobranca.md) | 5 modelos (valor único, implantação + mensalidade, manutenção, pacote de horas, assinatura): quando usar, prós, contras e armadilhas |
| [`proposta/proposta-1-pagina.md`](proposta/proposta-1-pagina.md) | modelo preenchível de proposta de uma página, com 3 opções |
| [`proposta/escopo.md`](proposta/escopo.md) | o que está e o que não está incluso, item por item |
| [`proposta/checklist-entrega.md`](proposta/checklist-entrega.md) | entrega, acessos, treinamento, documentação e período de ajustes |
| [`prompts/proposta-com-ia.md`](prompts/proposta-com-ia.md) | prompt para o ChatGPT ou o Claude montar a proposta a partir das respostas do cliente, sem inventar números |
| [`exemplos.md`](exemplos.md) | a calculadora rodada em 2 exemplos (clínica e escritório), com entradas e saídas |

## A conta, em uma linha

**Custo da tarefa** = horas por semana × pessoas × 52 ÷ 12 × hora com encargos.
**Economia** = custo da tarefa × parte que a automação tira − custo da ferramenta.
**Faixas** = implantação de 2, 4 ou 6 meses de economia + mensalidade de 10%, 15% ou 20% da economia.
**Piso** = suas horas × sua hora ÷ 0,65 (margem de 35%). Faixa abaixo do piso não vale para você.

O resultado é um **número de partida para testar**, não "o preço". Os multiplicadores são escolhas do kit, explicadas em [`exemplos.md`](exemplos.md), e você pode mudá-los.

## Como usar em 5 passos

1. **Baixe o kit.** Botão verde "Code" → "Download ZIP" no GitHub, ou `git clone https://github.com/inematds/kit-quanto-cobrar`.
2. **Pergunte ao cliente.** Quem faz a tarefa, quanto ganha, quantas horas por semana, quantas pessoas, quanto a automação vai tirar e quanto custam as ferramentas.
3. **Faça a conta.** Na planilha (veja "Como abrir a planilha") ou no terminal: `python3 calculadora/calcula.py --salario 2200 --encargos 70 --horas-semana 25 --pessoas 2 --automatiza 60 --custo-ferramenta 300 --minhas-horas 40 --minha-hora 80`.
4. **Escolha o modelo e escreva a proposta.** Leia `modelos-de-cobranca.md`, preencha `proposta/proposta-1-pagina.md` e `proposta/escopo.md`, ou use o prompt de `prompts/proposta-com-ia.md`.
5. **Entregue e anote.** Use `proposta/checklist-entrega.md` e anote as horas reais. Elas corrigem o seu próximo preço.

### Como abrir a planilha

Dois cliques no arquivo podem jogar tudo numa coluna só. Abra pela importação:

- **Google Sheets:** Arquivo → Importar → Upload → escolha o arquivo → tipo de separador "Vírgula".
- **Excel em português:** Dados → Obter Dados → De Texto/CSV → escolha o arquivo → delimitador "Vírgula".
- **LibreOffice:** Arquivo → Abrir → na janela de importação marque "Vírgula" e "Avaliar fórmulas".

**Testado no LibreOffice em 06/12/2026** (as fórmulas calcularam e bateram com o `calcula.py`). No Google Sheets e no Excel o caminho acima não foi testado aqui: se as fórmulas aparecerem como texto, abra no LibreOffice ou no Google Sheets e salve como `.xlsx`, ou use o `calcula.py`.

Troque só as células marcadas com ENTRADA (linhas 2 a 10). As fórmulas usam só soma, subtração, multiplicação e divisão, para funcionar igual em qualquer programa. Depois de abrir, salve como planilha (`.xlsx` ou `.ods`) para guardar a formatação.

## O processo, do início ao fim

🧠 = você faz · ⚙️ = a calculadora faz · 🤖 = o assistente de IA faz

| # | Passo | Comando ou onde | Quem |
|---|---|---|---|
| 1 | Baixar o kit | `git clone https://github.com/inematds/kit-quanto-cobrar` | 🧠 |
| 2 | Conferir a calculadora | `python3 calculadora/calcula.py --teste` | ⚙️ |
| 3 | Levantar os números com o cliente | perguntas do passo 2 acima | 🧠 |
| 4 | Calcular custo, economia e faixas | `calculadora/calcula.py` ou `calculadora/custo-da-tarefa.csv` | ⚙️ |
| 5 | Conferir o piso e escolher a faixa | seção "O seu lado da conta" da saída | 🧠 |
| 6 | Escolher o modelo de cobrança | `modelos-de-cobranca.md` | 🧠 |
| 7 | Escrever o escopo | `proposta/escopo.md` | 🧠 |
| 8 | Montar a proposta | `proposta/proposta-1-pagina.md` ou `prompts/proposta-com-ia.md` | 🧠 🤖 |
| 9 | Conferir que nenhum número foi inventado | tabela "Número na proposta · De onde veio" do prompt | 🧠 |
| 10 | Entregar | `proposta/checklist-entrega.md` | 🧠 |
| 11 | Anotar horas reais e respostas ("sim", "não", "caro") e ajustar um degrau | sua planilha de propostas | 🧠 |

## O que o kit não faz

O kit calcula quanto a tarefa custa para o cliente e quanto ele economiza, com os números que **você** coloca. **Ele não sabe o preço de mercado da sua cidade nem o salário do seu cliente**, e os valores dos exemplos são só exemplos. O preço que fecha também depende de confiança (caso entregue, indicação, depoimento) e de escopo bem escrito: a mesma conta pode valer mais para quem tem prova e menos para quem ainda não tem. Por isso o resultado é um número para testar: proponha firme, mantenha por umas dez propostas e ajuste.

## Cursos e kits relacionados

Para aprofundar, de graça, no INEMA:

- **Vendas com IA 4 · Do Zero ao Primeiro Cliente**, aula "Preço é teste": https://inematds.github.io/formacao-vendas-ia-primeiro-cliente-v72/aulas/preco/
- **Vendas com IA 2 · Playbook de Consultoria**, aula "Solução e preço que escala": https://inematds.github.io/formacao-vendas-ia-consultoria-v72/aulas/solucao-preco/
- **Kit Apareça no Google e no ChatGPT:** https://inematds.github.io/kit-apareca-nas-ias/guia/
- **Desafio 30 Dias:** https://inematds.github.io/desafio-30-dias/guia/
- **Kit Prompt Fotógrafo:** https://inematds.github.io/kit-prompt-fotografo/guia/
- **Kit Sem Aparecer:** https://inematds.github.io/kit-sem-aparecer/guia/
- **Atende Leads:** https://inematds.github.io/atende-leads/guia/

Tudo aberto e gratuito em [inema.club](https://inema.club).

## Licença

MIT, © 2026 INEMA. Use, adapte e compartilhe à vontade. Veja [LICENSE](LICENSE).
