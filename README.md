# Sistema de Gestão de Tarefas - Trabalho Final LP4

## 1. Descrição do Projeto

Este projeto é uma aplicação Web completa para gerenciamento de tarefas (To-Do List). O sistema permite cadastrar usuários e categorias, e criar tarefas vinculando-as a esses cadastros. O objetivo é demonstrar o uso de uma API RESTful com Python/Flask integrada a um banco de dados relacional MySQL.

## 2. Tecnologias Utilizadas

* **Back-end:** Python 3, Flask (Microframework).
* **Banco de Dados:** MySQL (via XAMPP), Biblioteca PyMySQL.
* **Front-end:** HTML5, CSS3, JavaScript (Fetch API).
* **IDE:** VS Code.

## 3. Estrutura do Banco de Dados

O sistema possui 3 tabelas principais com relacionamento 1:N:

* **Usuarios:** Armazena quem realizará a tarefa.
* **Categorias:** Classifica o tipo da tarefa (ex: Trabalho, Urgente).
* **Tarefas:** A entidade principal, que possui chaves estrangeiras para Usuarios e Categorias.

## 4. Como Executar o Projeto

### Pré-requisitos

* Python instalado.
* XAMPP (com MySQL rodando na porta 3307 ou ajustável no código) (Observação: A conexão com o banco está configurada para a porta 3307 no arquivo `database.py`. Caso use a porta padrão, altere para 3306).

### Passo a Passo

1. **Configurar o Banco:**

   * Abra o phpMyAdmin.
   * Crie um banco chamado `gestao_tarefas`.
   * Execute o script SQL disponível no arquivo `script_banco.sql` (ou na documentação abaixo).
2. **Instalar Dependências:**
   Abra o terminal na pasta do projeto e execute:

   ```bash
   pip install flask pymysql
   ```
3. **Rodar a API:**

   ```bash
   python app.py
   ```
4. **Acessar:**
   Abra o navegador em: `http://127.0.0.1:5000`

## 5. Endpoints da API (Exemplos)

* `GET /tarefas`: Lista todas as tarefas com dados relacionados (JOIN).
* `POST /tarefas`: Cria uma nova tarefa (JSON body).
* `PUT /tarefas/<id>`: Atualiza uma tarefa existente.
* `DELETE /tarefas/<id>`: Remove uma tarefa.
* (Existem endpoints similares para `/usuarios` e `/categorias`).

---

**Desenvolvido por:** Cleorbeth, Gustavo
