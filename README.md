# 🖩 Calculadora Shell & Python

Repositório com duas implementações de uma calculadora simples de linha de comando: uma em **Shell Script (Bash)** e outra em **Python 3**. Ambas realizam as quatro operações matemáticas básicas (soma, subtração, multiplicação e divisão).

---

## 📁 Estrutura do Repositório

```
calculadora/
├── calculadora.sh      # Versão em Shell Script (Bash)
├── calculadora.py      # Versão em Python 3
└── README.md           # Este arquivo
```

---

## 🐚 Como Executar o Arquivo Shell (`calculadora.sh`)

### Pré-requisitos

- Sistema operacional **Linux** ou **macOS** (ou WSL no Windows)
- **Bash** instalado (padrão na maioria dos sistemas Unix)
- Utilitário **`bc`** instalado (para cálculos com casas decimais)

Para instalar o `bc` caso não esteja disponível:

```bash
# Ubuntu / Debian
sudo apt install bc

# Fedora / RHEL
sudo dnf install bc

# macOS (com Homebrew)
brew install bc
```

### Passos para Execução

**1. Clone o repositório:**

```bash
git clone https://github.com/seu-usuario/calculadora.git
cd calculadora
```

**2. Dê permissão de execução ao script:**

```bash
chmod +x calculadora.sh
```

**3. Execute o script:**

```bash
./calculadora.sh
```

### Exemplo de Uso

```
===============================
       CALCULADORA SHELL
===============================
Digite o primeiro numero: 10
Digite o segundo numero: 4

Escolha a operação desejada:
1 - Soma
2 - Subtração
3 - Multiplicação
4 - Divisão

Digite o numero da operação desejada: 4
Resultado da divisão: 2.50
```

---

## 🐍 Explicação do Código Python (`calculadora.py`)

### Visão Geral

O script Python foi desenvolvido seguindo boas práticas de programação: cada operação matemática está isolada em sua própria função, o menu é separado da lógica de negócio, e há tratamento robusto de erros de entrada.

### Pré-requisitos

- **Python 3.6+** instalado

Verifique a versão instalada:

```bash
python3 --version
```

### Como Executar

```bash
python3 calculadora.py
```

### Estrutura e Explicação do Código

#### 1. Funções de Operação

```python
def soma(a: float, b: float) -> float:
def subtracao(a: float, b: float) -> float:
def multiplicacao(a: float, b: float) -> float:
def divisao(a: float, b: float) -> float:
```

Cada operação matemática é uma função separada que recebe dois valores `float` e retorna o resultado. A função `divisao` lança uma exceção `ValueError` caso o divisor seja zero, evitando erros de runtime.

#### 2. `exibir_menu()`

Responsável apenas por imprimir o menu de opções no terminal. Isolar a apresentação visual da lógica do programa facilita manutenção e testes.

#### 3. `obter_numero(prompt)`

```python
def obter_numero(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")
```

Função de validação de entrada. Usa um laço `while True` com `try/except` para continuar solicitando o número enquanto o usuário digitar valores não numéricos (ex.: letras ou símbolos). Isso evita que o programa quebre com entradas inesperadas.

#### 4. `main()`

```python
operacoes = {
    "1": ("Soma", soma),
    "2": ("Subtração", subtracao),
    "3": ("Multiplicação", multiplicacao),
    "4": ("Divisão", divisao),
}
```

O dicionário `operacoes` mapeia a escolha do usuário ao nome e à função correspondente. Isso elimina a necessidade de múltiplos `if/elif` e torna o código mais extensível — para adicionar uma nova operação, basta incluir uma nova entrada no dicionário.

O laço principal processa a escolha, chama `obter_numero()` duas vezes para capturar os operandos, e executa a operação com tratamento de erro para a divisão por zero.

#### 5. `if __name__ == "__main__"`

Garante que a função `main()` só seja executada quando o script for chamado diretamente, e não quando importado como módulo em outro arquivo Python.

### Exemplo de Uso

```
===============================
       CALCULADORA PYTHON
===============================
Escolha a operação desejada:
  1 - Soma
  2 - Subtração
  3 - Multiplicação
  4 - Divisão
  0 - Sair
===============================
Digite o número da operação desejada: 3
Digite o primeiro número: 7
Digite o segundo número: 6

Resultado da multiplicação: 42.00
```

---

## 📊 Comparativo entre as Versões

| Característica          | Shell Script        | Python              |
|-------------------------|---------------------|---------------------|
| Portabilidade           | Linux/macOS         | Multiplataforma     |
| Validação de entrada    | Básica              | Robusta (try/except)|
| Loop de operações       | Não (executa 1 vez) | Sim (menu contínuo) |
| Casas decimais          | Via `bc`            | Nativo              |
| Facilidade de extensão  | Moderada            | Alta                |

---

## 📝 Licença

Este projeto está sob a licença MIT. Consulte o arquivo `LICENSE` para mais detalhes.
