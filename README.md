# Implementação de Árvores de Busca Balanceadas (AVL e Rubro-Negra)

Este repositório contém as implementações das estruturas de dados **Árvore AVL** e **Árvore Rubro-Negra (ARN)** em Python, desenvolvidas como parte da Atividade 1 da disciplina de Projeto de Algoritmos II.

## Sobre o Projeto

* **Disciplina:** EN05217 - Projeto de Algoritmos II (2025.4 - T01)
* **Instituição:** Universidade Federal do Pará (UFPA) - Instituto de Ciências Exatas (ICEN) - Faculdade de Computação (FACOMP)
* **Objetivo:** Implementar e demonstrar o funcionamento de duas importantes árvores de busca auto-balanceadas.

---

## Estruturas de Dados Implementadas

O projeto utiliza a filosofia de Programação Orientada a Objetos (POO) para implementar as árvores.

### 1. Árvore AVL (`classe_arvore_avl.py` e `classe_no.py`)

A Árvore AVL foi implementada por Leonardo Cunha da Rocha.

* **Arquivo `classe_no.py`:** Define a classe base `No`, que armazena o `valor`, a `altura` e referências ao `esquerda`, `direita` e `pai`.
* **Arquivo `classe_arvore_avl.py`:** Contém a lógica de balanceamento:
    * **Inserção:** O método `novo_no` insere o valor e chama `atualizar_altura_dos_pais` e `verificar_balanceamento`.
    * **Balanceamento:** Implementa `rotacao_direita`, `rotacao_esquerda`, `dupla_rotacao_direita` e `dupla_rotacao_esquerda`. 
    * **Remoção:** O método `remover_no` lida com os casos de remoção e rebalanceia a árvore.

### 2. Árvore Rubro-Negra (ARN) (`arn.py`)

A Árvore Rubro-Negra foi implementada por Jhonata Bezerra Figueiredo.

* **Arquivo `arn.py`:** Define as classes `Node` (com atributos `key`, `val`, `color`) e `RedBlackTree`.
    * **Cores:** Utiliza `RED` (True) e `BLACK` (False) para os nós.
    * **Operações de Balanceamento:** Inclui os métodos `rotate_left`, `rotate_right` e `flip_colors`. 
    * **Inserção:** O método `_insert_recursive` aplica as regras de rebalanceamento após a inserção (rotações e trocas de cores).
    * **Busca e Remoção:** Possui métodos `search` e `delete`.

---
