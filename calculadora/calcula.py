#!/usr/bin/env python3
"""Kit Quanto Cobrar (INEMA) — calculadora do custo da tarefa manual e das faixas de preço.

Python puro, sem dependências. Valores em R$.

Uso rápido:
    python3 calcula.py --salario 2200 --encargos 70 --horas-semana 25 --pessoas 2 \
        --automatiza 60 --custo-ferramenta 300 --minhas-horas 40 --minha-hora 80

    python3 calcula.py --teste      # confere as contas com valores calculados à mão

Todas as suposições são entradas suas. O kit não sabe o salário da sua cidade nem
o preço do seu mercado: o resultado é um número de partida para TESTAR, não "o preço".
"""
import argparse
import sys

SEMANAS_POR_MES = 52 / 12  # 4,33 semanas em média por mês

# Faixas: (nome, meses de economia na implantação, % da economia na mensalidade)
FAIXAS_PADRAO = (
    ("Conservadora", 2, 10),
    ("Provável", 4, 15),
    ("Agressiva", 6, 20),
)
MARGEM_MINIMA = 35  # % — abaixo disso a conta não fecha para você


def reais(valor):
    """Formata em R$ no padrão brasileiro, sem depender do locale da máquina."""
    sinal = "-" if valor < 0 else ""
    inteiro, centavos = divmod(round(abs(valor) * 100), 100)
    milhar = f"{inteiro:,}".replace(",", ".")
    return f"{sinal}R$ {milhar},{centavos:02d}"


def calcula(salario=None, horas_mes_contrato=220, valor_hora=None, encargos=0.0,
            horas_semana=0.0, pessoas=1, automatiza=100.0, custo_ferramenta=0.0,
            minhas_horas=0.0, minha_hora=0.0, faixas=FAIXAS_PADRAO):
    """Devolve um dicionário com todas as contas. Percentuais entram como 70 (= 70 %)."""
    if valor_hora is None:
        if salario is None:
            raise ValueError("informe --salario (mensal) ou --valor-hora")
        if horas_mes_contrato <= 0:
            raise ValueError("--horas-contrato tem de ser maior que zero")
        valor_hora = salario / horas_mes_contrato
    for nome, v in (("encargos", encargos), ("horas por semana", horas_semana),
                    ("pessoas", pessoas), ("custo da ferramenta", custo_ferramenta),
                    ("minhas horas", minhas_horas), ("minha hora", minha_hora)):
        if v < 0:
            raise ValueError(f"{nome} não pode ser negativo")
    if not 0 <= automatiza <= 100:
        raise ValueError("--automatiza vai de 0 a 100 (%)")

    hora_com_encargos = valor_hora * (1 + encargos / 100)
    horas_mes_tarefa = horas_semana * pessoas * SEMANAS_POR_MES
    custo_mensal = horas_mes_tarefa * hora_com_encargos
    custo_anual = custo_mensal * 12
    horas_liberadas_mes = horas_mes_tarefa * automatiza / 100
    economia_bruta = custo_mensal * automatiza / 100
    economia_mensal = economia_bruta - custo_ferramenta
    economia_anual = economia_mensal * 12

    custo_seu = minhas_horas * minha_hora
    piso = custo_seu / (1 - MARGEM_MINIMA / 100) if custo_seu else 0.0

    linhas = []
    if economia_mensal > 0:
        for nome, meses, pct in faixas:
            implantacao = economia_mensal * meses
            mensalidade = economia_mensal * pct / 100
            retorno_meses = implantacao / (economia_mensal - mensalidade)
            margem = (implantacao - custo_seu) / implantacao * 100 if implantacao else 0
            linhas.append({
                "nome": nome, "meses": meses, "pct": pct,
                "implantacao": implantacao, "mensalidade": mensalidade,
                "retorno_meses": retorno_meses, "margem": margem,
                "abaixo_do_piso": implantacao < piso,
            })

    return {
        "valor_hora": valor_hora, "hora_com_encargos": hora_com_encargos,
        "horas_mes_tarefa": horas_mes_tarefa, "custo_mensal": custo_mensal,
        "custo_anual": custo_anual, "horas_liberadas_mes": horas_liberadas_mes,
        "economia_bruta": economia_bruta, "custo_ferramenta": custo_ferramenta,
        "economia_mensal": economia_mensal, "economia_anual": economia_anual,
        "custo_seu": custo_seu, "piso": piso, "faixas": linhas,
        "se_paga": economia_mensal > 0,
    }


def relatorio(r, entradas):
    h = lambda x: f"{x:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")
    out = []
    out.append("KIT QUANTO COBRAR — custo da tarefa e faixas de preço (valores em R$)")
    out.append("")
    out.append("ENTRADAS")
    for k, v in entradas:
        out.append(f"  {k}: {v}")
    out.append("")
    out.append("1. QUANTO A TAREFA MANUAL CUSTA HOJE")
    out.append(f"  Hora da pessoa (sem encargos) .......... {reais(r['valor_hora'])}")
    out.append(f"  Hora com encargos ...................... {reais(r['hora_com_encargos'])}")
    out.append(f"  Horas por mês gastas na tarefa ......... {h(r['horas_mes_tarefa'])} h")
    out.append(f"  Custo mensal da tarefa ................. {reais(r['custo_mensal'])}")
    out.append(f"  Custo anual da tarefa .................. {reais(r['custo_anual'])}")
    out.append("")
    out.append("2. QUANTO A AUTOMAÇÃO ECONOMIZA")
    out.append(f"  Horas liberadas por mês ................ {h(r['horas_liberadas_mes'])} h")
    out.append(f"  Economia bruta por mês ................. {reais(r['economia_bruta'])}")
    out.append(f"  (-) custo mensal da ferramenta ......... {reais(r['custo_ferramenta'])}")
    out.append(f"  Economia líquida por mês ............... {reais(r['economia_mensal'])}")
    out.append(f"  Economia líquida por ano ............... {reais(r['economia_anual'])}")
    out.append("")
    if not r["se_paga"]:
        out.append("3. FAIXAS DE PREÇO")
        out.append("  NÃO SE PAGA: a ferramenta custa mais do que a automação economiza.")
        out.append("  Antes de cobrar, reveja o escopo (outra tarefa, mais horas, ferramenta mais barata).")
        return "\n".join(out)
    out.append("3. FAIXAS DE PREÇO SUGERIDAS (número de partida para testar)")
    out.append("  Implantação = N meses de economia líquida · Mensalidade = % da economia líquida")
    out.append("  Retorno do cliente = implantação ÷ (economia − mensalidade)")
    for f in r["faixas"]:
        out.append(f"  {f['nome']:<13} implantação {reais(f['implantacao']):>14}  "
                   f"({f['meses']} meses)  + mensalidade {reais(f['mensalidade']):>12} "
                   f"({f['pct']}%)  · retorno em {h(f['retorno_meses'])} meses")
    out.append("")
    out.append("4. O SEU LADO DA CONTA")
    if r["custo_seu"]:
        out.append(f"  Seu custo de implantação (suas horas × sua hora) .. {reais(r['custo_seu'])}")
        out.append(f"  Piso com margem de {MARGEM_MINIMA}% .......................... {reais(r['piso'])}")
        for f in r["faixas"]:
            aviso = "  ⚠ ABAIXO DO PISO: não vale para você" if f["abaixo_do_piso"] else ""
            out.append(f"  {f['nome']:<13} sua margem {h(f['margem'])}%{aviso}")
    else:
        out.append("  Informe --minhas-horas e --minha-hora para ver a sua margem.")
    out.append("")
    out.append("Lembrete: preço é teste. Proponha firme, mantenha o mesmo número por umas dez")
    out.append("propostas e ajuste um degrau por vez. A mensalidade cobre MANUTENÇÃO; melhoria")
    out.append("(coisa nova) é cobrada à parte ou com cota de horas.")
    return "\n".join(out)


def teste():
    """Contas feitas à mão, para conferir que a fórmula não mudou."""
    erros = 0

    def perto(nome, obtido, esperado, tol=0.01):
        nonlocal erros
        ok = abs(obtido - esperado) <= tol
        if not ok:
            erros += 1
        print(f"  {'ok ' if ok else 'ERRO'} {nome}: {obtido:.2f} (esperado {esperado:.2f})")

    # Caso A: hora R$ 10, encargos 50 % -> 15/h; 13 h/semana, 3 pessoas -> 13*3*52/12 = 169 h/mês
    # custo = 169*15 = 2535; anual 30420; automatiza 80 % -> 2028; ferramenta 28 -> economia 2000
    # conservadora: 2*2000 = 4000; mensalidade 10 % = 200; retorno 4000/1800 = 2,22
    # suas horas 20 × 100 = 2000 -> piso 2000/0,65 = 3076,92; margem conservadora (4000-2000)/4000 = 50 %
    print("Caso A")
    r = calcula(valor_hora=10, encargos=50, horas_semana=13, pessoas=3, automatiza=80,
                custo_ferramenta=28, minhas_horas=20, minha_hora=100)
    perto("hora com encargos", r["hora_com_encargos"], 15)
    perto("horas/mês", r["horas_mes_tarefa"], 169)
    perto("custo mensal", r["custo_mensal"], 2535)
    perto("custo anual", r["custo_anual"], 30420)
    perto("economia mensal", r["economia_mensal"], 2000)
    perto("implantação conservadora", r["faixas"][0]["implantacao"], 4000)
    perto("mensalidade conservadora", r["faixas"][0]["mensalidade"], 200)
    perto("retorno conservadora", r["faixas"][0]["retorno_meses"], 4000 / 1800)
    perto("implantação agressiva", r["faixas"][2]["implantacao"], 12000)
    perto("piso", r["piso"], 3076.92)
    perto("margem conservadora", r["faixas"][0]["margem"], 50)

    # Caso B: salário 2200 / 220 h = R$ 10/h
    print("Caso B")
    r = calcula(salario=2200, encargos=0, horas_semana=12, pessoas=1, automatiza=100)
    perto("valor hora vindo do salário", r["valor_hora"], 10)
    perto("custo mensal", r["custo_mensal"], 12 * 52 / 12 * 10)

    # Caso C: ferramenta mais cara que a economia -> não se paga, sem faixas
    print("Caso C")
    r = calcula(valor_hora=10, horas_semana=1, pessoas=1, automatiza=50, custo_ferramenta=500)
    ok = (not r["se_paga"]) and r["faixas"] == []
    erros += 0 if ok else 1
    print(f"  {'ok ' if ok else 'ERRO'} não se paga e não sugere preço")

    # Caso D: zero hora -> custo zero, não se paga
    print("Caso D")
    r = calcula(valor_hora=10, horas_semana=0, pessoas=2)
    ok = r["custo_mensal"] == 0 and not r["se_paga"]
    erros += 0 if ok else 1
    print(f"  {'ok ' if ok else 'ERRO'} zero hora não gera preço")

    # Formatação R$
    print("Formatação")
    ok = reais(1234567.891) == "R$ 1.234.567,89" and reais(-5) == "-R$ 5,00"
    erros += 0 if ok else 1
    print(f"  {'ok ' if ok else 'ERRO'} {reais(1234567.891)} / {reais(-5)}")

    print("TUDO CERTO" if erros == 0 else f"{erros} ERRO(S)")
    return 0 if erros == 0 else 1


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Quanto custa a tarefa manual, quanto a automação economiza e 3 faixas de preço (R$).")
    p.add_argument("--salario", type=float, help="salário mensal da pessoa que faz a tarefa (R$)")
    p.add_argument("--horas-contrato", type=float, default=220,
                   help="horas de trabalho por mês no contrato dela (padrão 220)")
    p.add_argument("--valor-hora", type=float, help="ou: valor da hora direto (R$), no lugar do salário")
    p.add_argument("--encargos", type=float, default=0,
                   help="encargos e benefícios, em %% sobre o salário (ex.: 70)")
    p.add_argument("--horas-semana", type=float, help="horas por semana que CADA pessoa gasta na tarefa")
    p.add_argument("--pessoas", type=int, default=1, help="quantas pessoas fazem a tarefa")
    p.add_argument("--automatiza", type=float, default=100,
                   help="%% da tarefa que a automação tira das mãos da equipe (0 a 100)")
    p.add_argument("--custo-ferramenta", type=float, default=0,
                   help="custo mensal para rodar a automação, pago pelo cliente (R$)")
    p.add_argument("--minhas-horas", type=float, default=0, help="suas horas estimadas para implantar")
    p.add_argument("--minha-hora", type=float, default=0, help="quanto vale a sua hora (R$)")
    p.add_argument("--teste", action="store_true", help="roda os testes com contas feitas à mão")
    a = p.parse_args(argv)

    if a.teste:
        return teste()
    if a.horas_semana is None or (a.salario is None and a.valor_hora is None):
        p.error("informe --horas-semana e (--salario ou --valor-hora)")
    try:
        r = calcula(salario=a.salario, horas_mes_contrato=a.horas_contrato, valor_hora=a.valor_hora,
                    encargos=a.encargos, horas_semana=a.horas_semana, pessoas=a.pessoas,
                    automatiza=a.automatiza, custo_ferramenta=a.custo_ferramenta,
                    minhas_horas=a.minhas_horas, minha_hora=a.minha_hora)
    except ValueError as e:
        p.error(str(e))

    entradas = []
    if a.valor_hora is not None:
        entradas.append(("Valor da hora", reais(a.valor_hora)))
    else:
        entradas.append(("Salário mensal", f"{reais(a.salario)} ({a.horas_contrato:g} h/mês no contrato)"))
    entradas += [
        ("Encargos", f"{a.encargos:g}%"),
        ("Horas por semana na tarefa (por pessoa)", f"{a.horas_semana:g}"),
        ("Pessoas", str(a.pessoas)),
        ("Parte que a automação tira", f"{a.automatiza:g}%"),
        ("Custo mensal da ferramenta", reais(a.custo_ferramenta)),
        ("Suas horas para implantar", f"{a.minhas_horas:g}"),
        ("Sua hora", reais(a.minha_hora)),
    ]
    print(relatorio(r, entradas))
    return 0


if __name__ == "__main__":
    sys.exit(main())
