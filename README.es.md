# Kit Cuánto Cobrar (Kit Quanto Cobrar)

[![Kit Cuánto Cobrar](guia/assets/banner-es.jpg)](https://inematds.github.io/kit-quanto-cobrar/guia/es/)

**Descubre cuánto cobrar por una automatización con IA a partir de una cuenta que tu cliente entiende: cuánto cuesta hoy la tarea manual y cuánto ahorra.** Kit gratuito de INEMA, con calculadora (hoja de cálculo y script), modelos de cobro, propuesta de una página y un prompt que arma la propuesta sin inventar números.

🎬 Video: https://www.youtube.com/watch?v=jwpeuqQN2Jk

📖 Guía: https://inematds.github.io/kit-quanto-cobrar/guia/es/

[🇧🇷 Português](README.md) · [🇺🇸 English](README.en.md) · 🇪🇸 Español

## Para quién es

Para quien está empezando a vender automatización e IA: freelancer, consultor principiante, pequeña agencia. No necesitas ser programador. Si sabes abrir una hoja de cálculo, puedes usar el kit.

## Qué incluye el kit

| Archivo | Para qué sirve |
|---|---|
| [`calculadora/custo-da-tarefa.csv`](calculadora/custo-da-tarefa.csv) | hoja de cálculo con fórmulas: cambias las entradas y calcula el costo de la tarea, el ahorro y 3 rangos de precio |
| [`calculadora/calcula.py`](calculadora/calcula.py) | la misma cuenta en Python puro, sin instalar nada; `--teste` verifica las fórmulas |
| [`modelos-de-cobranca.md`](modelos-de-cobranca.md) | 5 modelos (pago único, implementación + mensualidad, mantenimiento, paquete de horas, suscripción): cuándo usarlos, ventajas, desventajas y trampas |
| [`proposta/proposta-1-pagina.md`](proposta/proposta-1-pagina.md) | plantilla rellenable de propuesta de una página, con 3 opciones |
| [`proposta/escopo.md`](proposta/escopo.md) | qué está incluido y qué no, punto por punto |
| [`proposta/checklist-entrega.md`](proposta/checklist-entrega.md) | entrega, accesos, capacitación, documentación y período de ajustes |
| [`prompts/proposta-com-ia.md`](prompts/proposta-com-ia.md) | prompt para que ChatGPT o Claude arme la propuesta a partir de las respuestas del cliente, sin inventar números |
| [`exemplos.md`](exemplos.md) | la calculadora aplicada a 2 ejemplos (clínica y oficina), con entradas y salidas |

## La cuenta, en una línea

**Costo de la tarea** = horas por semana × personas × 52 ÷ 12 × hora con cargas sociales.
**Ahorro** = costo de la tarea × parte que elimina la automatización − costo de la herramienta.
**Rangos** = implementación de 2, 4 o 6 meses de ahorro + mensualidad del 10%, 15% o 20% del ahorro.
**Piso** = tus horas × tu tarifa por hora ÷ 0,65 (margen del 35%). Un rango por debajo del piso no te conviene.

El resultado es un **número de partida para probar**, no "el precio". Los multiplicadores son decisiones del kit, explicadas en [`exemplos.md`](exemplos.md), y puedes cambiarlos.

## Cómo usarlo en 5 pasos

1. **Descarga el kit.** Botón verde "Code" → "Download ZIP" en GitHub, o `git clone https://github.com/inematds/kit-quanto-cobrar`.
2. **Pregúntale al cliente.** Quién hace la tarea, cuánto gana, cuántas horas por semana, cuántas personas, cuánto eliminará la automatización y cuánto cuestan las herramientas.
3. **Haz la cuenta.** En la hoja de cálculo (ver "Cómo abrir la hoja de cálculo") o en la terminal: `python3 calculadora/calcula.py --salario 2200 --encargos 70 --horas-semana 25 --pessoas 2 --automatiza 60 --custo-ferramenta 300 --minhas-horas 40 --minha-hora 80`.
4. **Elige el modelo y escribe la propuesta.** Lee `modelos-de-cobranca.md`, completa `proposta/proposta-1-pagina.md` y `proposta/escopo.md`, o usa el prompt de `prompts/proposta-com-ia.md`.
5. **Entrega y toma nota.** Usa `proposta/checklist-entrega.md` y anota las horas reales. Ellas corrigen tu próximo precio.

### Cómo abrir la hoja de cálculo

Hacer doble clic en el archivo puede meter todo en una sola columna. Ábrelo así:

- **Google Sheets:** Archivo → Importar → Subir → elige el archivo → tipo de separador "Coma".
- **Excel en español:** Datos → Obtener datos → Desde texto/CSV → elige el archivo → delimitador "Coma".
- **LibreOffice:** Archivo → Abrir → en la ventana de importación marca "Coma" y "Evaluar fórmulas".

**Probado en LibreOffice el 06/12/2026** (las fórmulas calcularon y coincidieron con `calcula.py`). Los caminos de Google Sheets y Excel no se probaron aquí: si las fórmulas aparecen como texto, abre el archivo en LibreOffice o en Google Sheets y guárdalo como `.xlsx`, o usa `calcula.py`.

Cambia solo las celdas marcadas con ENTRADA (filas 2 a 10). Las fórmulas usan solo suma, resta, multiplicación y división, para que funcionen igual en cualquier programa. Después de abrirla, guárdala como hoja de cálculo (`.xlsx` u `.ods`) para conservar el formato.

## El proceso, de principio a fin

🧠 = lo haces tú · ⚙️ = lo hace la calculadora · 🤖 = lo hace el asistente de IA

| # | Paso | Comando o dónde | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/kit-quanto-cobrar` | 🧠 |
| 2 | Verificar la calculadora | `python3 calculadora/calcula.py --teste` | ⚙️ |
| 3 | Reunir los números con el cliente | preguntas del paso 2 de arriba | 🧠 |
| 4 | Calcular costo, ahorro y rangos | `calculadora/calcula.py` o `calculadora/custo-da-tarefa.csv` | ⚙️ |
| 5 | Verificar el piso y elegir el rango | sección "Tu lado de la cuenta" de la salida | 🧠 |
| 6 | Elegir el modelo de cobro | `modelos-de-cobranca.md` | 🧠 |
| 7 | Escribir el alcance | `proposta/escopo.md` | 🧠 |
| 8 | Armar la propuesta | `proposta/proposta-1-pagina.md` o `prompts/proposta-com-ia.md` | 🧠 🤖 |
| 9 | Verificar que no se haya inventado ningún número | tabla "Número en la propuesta · De dónde salió" del prompt | 🧠 |
| 10 | Entregar | `proposta/checklist-entrega.md` | 🧠 |
| 11 | Anotar horas reales y respuestas ("sí", "no", "caro") y ajustar un escalón | tu hoja de cálculo de propuestas | 🧠 |

## Lo que el kit no hace

El kit calcula cuánto le cuesta la tarea al cliente y cuánto ahorra, con los números que **tú** introduces. **No conoce el precio de mercado de tu ciudad ni el salario de tu cliente**, y los valores de los ejemplos son solo ejemplos. El precio que cierra también depende de la confianza (caso entregado, recomendación, testimonio) y de un alcance bien escrito: la misma cuenta puede valer más para quien tiene pruebas y menos para quien todavía no las tiene. Por eso el resultado es un número para probar: propón con firmeza, mantenlo durante unas diez propuestas y ajusta.

## Cursos y kits relacionados

Para profundizar, gratis, en INEMA:

- **Ventas con IA 4 · De Cero al Primer Cliente (Vendas com IA 4 · Do Zero ao Primeiro Cliente)**, clase "El precio es una prueba": https://inematds.github.io/formacao-vendas-ia-primeiro-cliente-v72/aulas/preco/
- **Ventas con IA 2 · Playbook de Consultoría (Vendas com IA 2 · Playbook de Consultoria)**, clase "Solución y precio que escala": https://inematds.github.io/formacao-vendas-ia-consultoria-v72/aulas/solucao-preco/
- **Kit Aparece en Google y en ChatGPT (Kit Apareça no Google e no ChatGPT):** https://inematds.github.io/kit-apareca-nas-ias/guia/
- **Desafío 30 Días (Desafio 30 Dias):** https://inematds.github.io/desafio-30-dias/guia/
- **Kit Prompt Fotógrafo (Kit Prompt Fotógrafo):** https://inematds.github.io/kit-prompt-fotografo/guia/
- **Kit Sin Aparecer (Kit Sem Aparecer):** https://inematds.github.io/kit-sem-aparecer/guia/
- **Atiende Leads (Atende Leads):** https://inematds.github.io/atende-leads/guia/

Todo abierto y gratuito en [inema.club](https://inema.club).

## Licencia

MIT, © 2026 INEMA. Úsalo, adáptalo y compártelo libremente. Consulta [LICENSE](LICENSE).
