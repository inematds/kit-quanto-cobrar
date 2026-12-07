# Pricing Kit (Kit Quanto Cobrar)

[![Pricing Kit](guia/assets/banner-en.jpg)](https://inematds.github.io/kit-quanto-cobrar/guia/en/)

**Know how much to charge for an AI automation based on math your client understands: how much the manual task costs today and how much they save.** A free kit from INEMA, with a calculator (spreadsheet and script), pricing models, a one-page proposal, and a prompt that builds the proposal without making up numbers.

🎬 Video: https://www.youtube.com/watch?v=jwpeuqQN2Jk

📖 Guide: https://inematds.github.io/kit-quanto-cobrar/guia/en/

[🇧🇷 Português](README.md) · 🇺🇸 English · [🇪🇸 Español](README.es.md)

## Who it's for

For anyone starting to sell automation and AI: freelancers, beginner consultants, small agencies. You don't need to be a programmer. If you can open a spreadsheet, you can use the kit.

## What's in the kit

| File | What it's for |
|---|---|
| [`calculadora/custo-da-tarefa.csv`](calculadora/custo-da-tarefa.csv) | spreadsheet with formulas: you change the inputs and it calculates the task cost, the savings, and 3 price tiers |
| [`calculadora/calcula.py`](calculadora/calcula.py) | the same math in plain Python, nothing to install; `--teste` checks the formulas |
| [`modelos-de-cobranca.md`](modelos-de-cobranca.md) | 5 models (one-time fee, setup + monthly fee, maintenance, hour package, subscription): when to use them, pros, cons, and pitfalls |
| [`proposta/proposta-1-pagina.md`](proposta/proposta-1-pagina.md) | fillable one-page proposal template, with 3 options |
| [`proposta/escopo.md`](proposta/escopo.md) | what is and isn't included, item by item |
| [`proposta/checklist-entrega.md`](proposta/checklist-entrega.md) | delivery, access, training, documentation, and adjustment period |
| [`prompts/proposta-com-ia.md`](prompts/proposta-com-ia.md) | prompt for ChatGPT or Claude to build the proposal from the client's answers, without making up numbers |
| [`exemplos.md`](exemplos.md) | the calculator run on 2 examples (clinic and office), with inputs and outputs |

## The math, in one line

**Task cost** = hours per week × people × 52 ÷ 12 × hourly rate with payroll costs.
**Savings** = task cost × share the automation removes − tool cost.
**Tiers** = setup of 2, 4, or 6 months of savings + monthly fee of 10%, 15%, or 20% of the savings.
**Floor** = your hours × your hourly rate ÷ 0.65 (35% margin). A tier below the floor isn't worth it for you.

The result is a **starting number to test**, not "the price". The multipliers are choices made by the kit, explained in [`exemplos.md`](exemplos.md), and you can change them.

## How to use it in 5 steps

1. **Download the kit.** Green "Code" button → "Download ZIP" on GitHub, or `git clone https://github.com/inematds/kit-quanto-cobrar`.
2. **Ask the client.** Who does the task, how much they earn, how many hours per week, how many people, how much the automation will remove, and how much the tools cost.
3. **Do the math.** In the spreadsheet (see "How to open the spreadsheet") or in the terminal: `python3 calculadora/calcula.py --salario 2200 --encargos 70 --horas-semana 25 --pessoas 2 --automatiza 60 --custo-ferramenta 300 --minhas-horas 40 --minha-hora 80`.
4. **Choose the model and write the proposal.** Read `modelos-de-cobranca.md`, fill in `proposta/proposta-1-pagina.md` and `proposta/escopo.md`, or use the prompt in `prompts/proposta-com-ia.md`.
5. **Deliver and take notes.** Use `proposta/checklist-entrega.md` and record your actual hours. They correct your next price.

### How to open the spreadsheet

Double-clicking the file may dump everything into a single column. Open it like this:

- **Google Sheets:** File → Import → Upload → choose the file → separator type "Comma".
- **Excel in Portuguese:** Data → Get Data → From Text/CSV → choose the file → delimiter "Comma".
- **LibreOffice:** File → Open → in the import window check "Comma" and "Evaluate formulas".

**Tested in LibreOffice on 06/12/2026** (the formulas calculated and matched `calcula.py`). The Google Sheets and Excel paths above were not tested here: if the formulas show up as text, open the file in LibreOffice or Google Sheets and save it as `.xlsx`, or use `calcula.py`.

Only change the cells marked ENTRADA (input) (rows 2 to 10). The formulas use only addition, subtraction, multiplication, and division, so they work the same in any program. After opening, save it as a spreadsheet (`.xlsx` or `.ods`) to keep the formatting.

## The process, from start to finish

🧠 = you do it · ⚙️ = the calculator does it · 🤖 = the AI assistant does it

| # | Step | Command or where | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/kit-quanto-cobrar` | 🧠 |
| 2 | Check the calculator | `python3 calculadora/calcula.py --teste` | ⚙️ |
| 3 | Gather the numbers with the client | questions from step 2 above | 🧠 |
| 4 | Calculate cost, savings, and tiers | `calculadora/calcula.py` or `calculadora/custo-da-tarefa.csv` | ⚙️ |
| 5 | Check the floor and choose the tier | "O seu lado da conta" (Your side of the math) section of the output | 🧠 |
| 6 | Choose the pricing model | `modelos-de-cobranca.md` | 🧠 |
| 7 | Write the scope | `proposta/escopo.md` | 🧠 |
| 8 | Build the proposal | `proposta/proposta-1-pagina.md` or `prompts/proposta-com-ia.md` | 🧠 🤖 |
| 9 | Check that no number was made up | "Número na proposta · De onde veio" (Number in the proposal · Where it came from) table in the prompt | 🧠 |
| 10 | Deliver | `proposta/checklist-entrega.md` | 🧠 |
| 11 | Record actual hours and responses ("yes", "no", "too expensive") and adjust one step | your proposals spreadsheet | 🧠 |

## What the kit doesn't do

The kit calculates how much the task costs the client and how much they save, using the numbers **you** enter. **It doesn't know the market price in your city or your client's salaries**, and the values in the examples are just examples. The price that closes the deal also depends on trust (delivered case, referral, testimonial) and on a well-written scope: the same math can be worth more for someone with proof and less for someone who doesn't have it yet. That's why the result is a number to test: propose it firmly, keep it for about ten proposals, and adjust.

## Related courses and kits

To go deeper, for free, at INEMA:

- **Sales with AI 4 · From Zero to Your First Client (Vendas com IA 4 · Do Zero ao Primeiro Cliente)**, lesson "Price is a test" ("Preço é teste"): https://inematds.github.io/formacao-vendas-ia-primeiro-cliente-v72/aulas/preco/
- **Sales with AI 2 · Consulting Playbook (Vendas com IA 2 · Playbook de Consultoria)**, lesson "Solution and pricing that scales" ("Solução e preço que escala"): https://inematds.github.io/formacao-vendas-ia-consultoria-v72/aulas/solucao-preco/
- **Show Up on Google and ChatGPT Kit (Kit Apareça no Google e no ChatGPT):** https://inematds.github.io/kit-apareca-nas-ias/guia/
- **30-Day Challenge (Desafio 30 Dias):** https://inematds.github.io/desafio-30-dias/guia/
- **Photographer Prompt Kit (Kit Prompt Fotógrafo):** https://inematds.github.io/kit-prompt-fotografo/guia/
- **Faceless Kit (Kit Sem Aparecer):** https://inematds.github.io/kit-sem-aparecer/guia/
- **Lead Responder (Atende Leads):** https://inematds.github.io/atende-leads/guia/

Everything is open and free at [inema.club](https://inema.club).

## License

MIT, © 2026 INEMA. Use, adapt, and share freely. See [LICENSE](LICENSE).
