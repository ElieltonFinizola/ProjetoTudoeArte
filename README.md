
# TudoeArte - Sistema de Gerenciamento Comercial

## Sobre o projeto

O TudoeArte é um sistema de gerenciamento comercial
desenvolvido em Python para uma loja de produtos
personalizados, como canecas, garrafas e artigos
de sublimação.

O projeto foi desenvolvido como atividade acadêmica
da disciplina de Coding, do curso de Análise e
Desenvolvimento de Sistemas da UNINASSAU.

## Objetivo

Desenvolver um sistema capaz de organizar clientes,
produtos, pedidos, estoque e informações financeiras,
aplicando conceitos fundamentais de programação
e regras de negócio.

## Informações acadêmicas

- Instituição: UNINASSAU - João Pessoa
- Curso: Análise e Desenvolvimento de Sistemas
- Disciplina: Coding
- Professor: Joseph Donald de Maceno Vieira
- Aluno: Elielton Da Silva Martins
- Ano: 2026
- Versão do sistema: 1.0

## Tecnologias utilizadas

- Python 3
- Visual Studio Code
- Git
- GitHub
- Markdown
- ChatGPT como ferramenta de apoio

## Funcionalidades

### Gerenciamento de clientes

- Cadastro de clientes.
- Consulta de clientes.
- Alteração de informações.
- Exclusão de clientes.
- Validação do formato do CPF.
- Bloqueio de cadastros duplicados.

### Gerenciamento de produtos

- Cadastro de produtos.
- Consulta de produtos.
- Alteração de informações.
- Exclusão de produtos.
- Controle de preços de custo e venda.
- Cálculo do lucro bruto unitário.
- Validação de valores e códigos duplicados.

### Gerenciamento de pedidos

- Cadastro de pedidos.
- Consulta de pedidos.
- Cancelamento de pedidos.
- Integração entre clientes e produtos.
- Cálculo automático do valor da venda.
- Atualização automática do estoque.
- Devolução ao estoque após cancelamento.

### Controle de estoque

- Consulta de estoque.
- Reposição de mercadorias.
- Identificação de estoque baixo.
- Identificação de produtos sem estoque.
- Cálculo do valor das mercadorias armazenadas.

### Relatório de vendas

- Total de pedidos.
- Pedidos confirmados.
- Pedidos cancelados.
- Quantidade de produtos vendidos.
- Faturamento total.
- Custo das vendas.
- Lucro bruto.
- Margem bruta.

## Regras de negócio

1. Não permitir clientes com CPF duplicado.
2. Exigir CPF com 11 dígitos numéricos.
3. Não permitir códigos de produtos duplicados.
4. Não permitir preços iguais ou inferiores a zero.
5. Não permitir preço de venda inferior ao custo.
6. Não permitir estoque negativo.
7. Exigir clientes e produtos cadastrados para vendas.
8. Não permitir vendas acima do estoque disponível.
9. Atualizar o estoque após a confirmação da venda.
10. Devolver produtos ao estoque após cancelamento.
11. Impedir cancelamentos duplicados.
12. Impedir exclusão de clientes vinculados a pedidos.
13. Impedir exclusão de produtos vinculados a pedidos.
14. Permitir reposições somente com valores positivos.
15. Considerar somente pedidos confirmados nos
    cálculos financeiros.

## Estrutura do projeto

    ProjetoTudoeArte/
    ├── main.py
    ├── clientes.py
    ├── produtos.py
    ├── pedidos.py
    ├── estoque.py
    ├── relatorios.py
    ├── PROMPTS_IA.md
    ├── README.md
    └── .gitignore

## Organização dos módulos

| Arquivo | Responsabilidade |
|---|---|
| main.py | Menu principal |
| clientes.py | CRUD de clientes |
| produtos.py | CRUD de produtos |
| pedidos.py | Gerenciamento de pedidos |
| estoque.py | Controle de estoque |
| relatorios.py | Relatórios financeiros |
| PROMPTS_IA.md | Documentação do uso de IA |
| README.md | Documentação do projeto |
| .gitignore | Controle de arquivos ignorados pelo Git |

## Armazenamento de dados

O sistema utiliza listas e dicionários em Python
para armazenar os registros em memória.

Não são utilizados bancos de dados ou arquivos
externos para armazenamento permanente dos dados.

Ao encerrar o programa, os registros cadastrados
durante a execução são perdidos.

## Como executar o projeto

### Pré-requisitos

- Python 3 instalado.
- Git instalado para clonar o repositório.

### Clonar o repositório

```bash
git clone https://github.com/ElieltonFinizola/ProjetoTudoeArte.git
```

### Acessar a pasta

```bash
cd ProjetoTudoeArte
```

### Executar o sistema

```bash
python3 main.py
```

O projeto utiliza recursos nativos do Python,
sem necessidade de instalar bibliotecas externas.

## Menu principal

    ==================================================
                      TUDOEARTE
        Sistema de Gerenciamento de Personalizados
    ==================================================

    1 - Gerenciar clientes
    2 - Gerenciar produtos
    3 - Gerenciar pedidos
    4 - Controle de estoque
    5 - Relatório de vendas
    6 - Sobre o sistema
    0 - Sair

## Testes realizados

Durante o desenvolvimento foram realizados testes
manuais das funcionalidades e regras de negócio.

Entre os testes realizados estão:

- Cadastro, consulta, alteração e exclusão de clientes.
- Cadastro, consulta, alteração e exclusão de produtos.
- Bloqueio de registros duplicados.
- Bloqueio de estoque insuficiente.
- Cancelamento de pedidos.
- Bloqueio de cancelamentos duplicados.
- Reposição de estoque.
- Proteção de registros vinculados.
- Validação dos cálculos financeiros.

### Exemplo de resultado obtido

| Informação | Resultado |
|---|---|
| Total de pedidos | 2 |
| Pedidos confirmados | 1 |
| Pedidos cancelados | 1 |
| Produtos vendidos | 5 |
| Faturamento | R$ 150,00 |
| Custo das vendas | R$ 60,00 |
| Lucro bruto | R$ 90,00 |
| Margem bruta | 60% |

## Versionamento

O desenvolvimento foi organizado utilizando
Git e GitHub, com commits, branches e Pull Requests.

### Branches utilizadas

- main
- feature/clientes
- feature/produtos
- feature/pedidos

## Utilização de Inteligência Artificial

O ChatGPT foi utilizado como ferramenta de apoio
ao desenvolvimento, aprendizado, revisão de código
e análise das funcionalidades e regras de negócio.

Os três prompts de revisão, seus objetivos e
resultados estão documentados no arquivo:

[PROMPTS_IA.md](PROMPTS_IA.md)

## Limitações

- Armazenamento temporário em memória.
- Interface exclusivamente pelo terminal.
- Validação do CPF apenas pelo formato.
- Ausência de persistência dos registros.

## Desenvolvedores

- Elielton da Silva Martins

## Considerações finais

O projeto TudoeArte possibilitou a aplicação prática
dos conhecimentos adquiridos na disciplina de Coding,
incluindo lógica de programação, funções, estruturas
de dados, modularização, tratamento de exceções,
regras de negócio e controle de versionamento.

---

Projeto acadêmico - UNINASSAU - 2026.
