# Semana 07 - Turma 2 (Sem-07-T2)

Exercícios de **estruturas condicionais** em Python, com funções organizadas em entrada, processamento e saída de dados.

---

## Questão 1 — Nome, estado civil e contagem de caracteres (`Sem-07-T2-q1.py`)

**Enunciado:** Leia o nome e o estado civil de uma pessoa (1 = casado, 2 = solteiro). Se casada, leia também o nome do cônjuge. Mostre o total de caracteres do(s) nome(s).

**Como funciona:**

1. `entrada()` — lê o nome (com `.strip()`) e o estado civil. Se for casado (1), lê também o nome do cônjuge. Caso contrário, retorna `None` para o cônjuge.
2. `processamento(nome, estado_civil, nome_conjuge)` — se casado, soma `len(nome) + len(nome_conjuge)`; se solteiro, usa apenas `len(nome)`.
3. `saida(total_caracteres)` — imprime o total de caracteres.

**Conceitos utilizados:** `if/else`, `len()`, `.strip()`, retorno condicional de valores (`None`).

---

## Questão 2 — Contagem de dígitos pares (`Sem-07-T2-q2.py`)

**Enunciado:** Leia um número inteiro entre 100 e 999 e mostre quantos dígitos pares ele possui. Exemplo: 245 → 2 dígitos pares; 135 → 0 dígitos pares.

**Como funciona:**

1. `entrada()` — lê o número inteiro.
2. `processamento(numero)` — converte o número para string com `str()` e percorre cada dígito com um `for`. Para cada dígito, verifica se é par (`int(digito) % 2 == 0`) e incrementa o contador.
3. `saida(contagem_pares)` — imprime a quantidade de dígitos pares.

**Conceitos utilizados:** `str()`, laço `for` sobre string, `int()`, operador `%`.

---

## Questão 3 — Contagem de dígitos ímpares (`Sem-07-T2-q3.py`)

**Enunciado:** Leia um número inteiro entre 10 e 99 e mostre: "Nenhum dígito é ímpar", "Apenas um dígito é ímpar" ou "Os dois dígitos são ímpares".

**Como funciona:**

1. `entrada()` — lê o número inteiro.
2. `processamento(numero)` — converte para string e percorre cada dígito com `for`. Conta quantos são ímpares (`int(digito) % 2 != 0`). Retorna a mensagem correspondente com `if/elif/else` baseado na contagem (0, 1 ou 2).
3. `saida(mensagem)` — imprime a mensagem.

**Conceitos utilizados:** `str()`, laço `for`, operador `%`, `if/elif/else`.

---

## Questão 4 — Signo do zodíaco (`Sem-07-T2-q4.py`)

**Enunciado:** Leia a data de nascimento (dia e mês) e informe o signo do zodíaco correspondente.

**Como funciona:**

1. `entrada()` — lê o dia e o mês como inteiros.
2. `processamento(dia, mes)` — usa uma cadeia de `if/elif/else` com operadores lógicos (`and`, `or`) para verificar em qual faixa de datas o aniversário se encaixa e retorna o signo:
   - Áries (21/03 – 19/04), Touro (20/04 – 20/05), Gêmeos (21/05 – 21/06), Câncer (22/06 – 22/07), Leão (23/07 – 22/08), Virgem (23/08 – 22/09), Libra (23/09 – 22/10), Escorpião (23/10 – 21/11), Sagitário (22/11 – 21/12), Capricórnio (22/12 – 19/01), Aquário (20/01 – 18/02), Peixes (19/02 – 20/03).
3. `saida(signo)` — imprime o signo.

**Conceitos utilizados:** `if/elif/else`, operadores `and`/`or`, comparações encadeadas.

---

## Questão 5 — Ordenação de três números (`Sem-07-T2-q5.py`)

**Enunciado:** Leia três números inteiros e mostre-os em ordem crescente, um abaixo do outro.

**Como funciona:**

1. `entrada()` — lê três números inteiros.
2. `processamento(num1, num2, num3)` — usa `min()` e `max()` para encontrar o menor e o maior. O valor do meio é calculado subtraindo o menor e o maior da soma total (`num1 + num2 + num3 - menor - maior`).
3. `saida(menor, meio, maior)` — imprime os três valores em linhas separadas usando `\n` na f-string.

**Conceitos utilizados:** `min()`, `max()`, aritmética para encontrar o valor intermediário, `\n` para quebra de linha.
