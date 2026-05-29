# Critério de Estabilidade de Routh-Hurwitz em Python

Este repositório contém uma implementação estrutural em **Python** do Critério de Estabilidade de Routh-Hurwitz. O projeto foi desenvolvido como atividade prática para a disciplina de **Controle de Sistemas Dinâmicos**.

O algoritmo analisa a estabilidade de funções de transferência de malha fechada a partir dos coeficientes polinomiais do denominador (equação característica), sem a necessidade de calcular explicitamente as raízes.

---

## 📌 Recursos do Algoritmo

*   **Validação de Entrada:** Impede a inserção de coeficientes puramente nulos ou vazios.
*   **Construção Automática da Matriz:** Organiza os termos pares e ímpares dinamicamente.
*   **Tratamento de Linha com Zero:** Substitui automaticamente o primeiro elemento nulo de uma linha por um valor infinitesimal ($\epsilon$ = $10^{-6}$) para permitir a continuidade da divisão.
*   **Análise de Mudança de Sinal:** Conta as transições de sinal na primeira coluna para determinar a quantidade de polos no semiplano direito (instáveis).
*   **Detecção de Estabilidade Marginal:** Identifica linhas completas de zeros que indicam a presença de polos sobre o eixo imaginário ($j\omega$).

---

## 📁 Estrutura do Arquivo Principal

O script está concentrado em `alg_routh.py` e executa o seguinte fluxo no método `main()`:
1.  `lerNumerador()` e `lerDenominador()`: Captura os coeficientes (ordem decrescente de grau). Uma entrada não numérica encerra a leitura.
2.  `verificarPositividade()`: Análise prévia de condições necessárias de estabilidade.
3.  `geraMatrizCoefientes()` e `preencherMatriz()`: Constrói e calcula passo a passo a tabela de Routh através do determinante clássico.
4.  `analiseColuna1()` e `polosSobreEixo()`: Define o veredito final do sistema.

---

## 🚀 Como Executar e Testar

### Pré-requisitos
*   Python 3.x instalado.

### Execução
1. Execute o arquivo principal no terminal:
   ```bash
   python alg_routh.py
   ```
2. Digite os coeficientes um a um pressionando `Enter`.
3. Para **encerrar a inserção** de um polinômio, digite qualquer letra (ex: `f`, `fim`, `p`) e pressione `Enter`.

---

## 💻 Exemplos de Uso e Testes

Abaixo estão demonstrados três cenários reais de execução baseados nos testes preparados no projeto.

### 1. Sistema Estável
*   **Denominador desejado:** \(s^3 + 10s^2 + 29s + 20 = 0\)
*   **Entrada no terminal:** `1` → `10` → `29` → `20` → `f`

**Saída esperada no terminal:**
```text
Equacao caracteristica do denominador: 
1.0*s^3 + 10.0*s^2 + 29.0*s^1 + 20.0 = 0 

Calculando...
[  s^3  1.00  29.00  ]
[  s^2  10.00  20.00  ]
[  s^1  27.00  0.00  ]
[  s^0  20.00  0.00  ]

-- CONCLUSOES ------------------------------------------------
- SISTEMA ESTÁVEL: True
- QUANT. PÓLOS NO SEMI-PLANO POSITIVO: 0 
```

### 2. Sistema Instável (Mudança de Sinal)
*   **Denominador desejado:** \(s^2 - 2s + 2 = 0\)
*   **Entrada no terminal:** `1` → `-2` → `2` → `f`

**Saída esperada no terminal:**
```text
Equacao caracteristica do denominador: 
1.0*s^2 - 2.0*s^1 + 2.0 = 0 

Calculando...
[  s^2  1.00  2.00  ]
[  s^1  -2.00  0.00  ]
[  s^0  2.00  0.00  ]

-- CONCLUSOES ------------------------------------------------
- SISTEMA ESTÁVEL: False
- QUANT. PÓLOS NO SEMI-PLANO POSITIVO: 2 
```
*(Nota: Ocorreram duas mudanças de sinal na primeira coluna: de \(1\) para \(-2\), e de \(-2\) para \(2\))*.

### 3. Sistema Marginalmente Estável (Polos no Eixo Imaginário)
*   **Denominador desejado:** \(s^2 + 4 = 0\)
*   **Entrada no terminal:** `1` → `0` → `4` → `f`

**Saída esperada no terminal:**
```text
Equacao caracteristica do denominador: 
1.0*s^2 + 4.0 = 0 

Calculando...
[  s^2  1.00  4.00  ]
[  s^1  0.00  0.00  ]

-- CONCLUSOES ------------------------------------------------
- SISTEMA É MARGINALMENTE ESTÁVEL (pólos sobre o eixo complexo)
- QUANT. PÓLOS NO SEMI-PLANO POSITIVO: 0 
```

---

## 🛠️ Tecnologias Utilizadas

*   **Python 3** (Sem dependências de bibliotecas externas, utilizando apenas lógica estruturada e matrizes nativas).

## 👤 Autor

*   **Iviner Cássio** - [ivinercassio](https://github.com)
