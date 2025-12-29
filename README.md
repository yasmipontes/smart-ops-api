# Smart Ops API - Sistema de Gestão de Operações

## 📋 Sobre o Projeto
O **Smart Ops API** é uma solução backend desenvolvida para gerenciar e auditar operações críticas dentro de um fluxo de trabalho corporativo. 

O objetivo principal deste projeto foi construir uma arquitetura limpa e escalável que garanta a integridade dos dados relacionais, permitindo o rastreamento completo de quem executou cada ação no sistema.

### 🎯 Foco Técnico
Este projeto foi desenvolvido demonstrando competências exigidas para ambientes de alta performance:
* **Modelagem de Dados Relacional (SQL):** Uso de chaves estrangeiras e integridade referencial.
* **Orientação a Objetos (OOP):** Uso de herança de classes para manter o código limpo (DRY).
* **API Restful:** Padronização de rotas e status codes HTTP.

## 🛠 Tecnologias Utilizadas
* **Linguagem:** Python 3.10+
* **Framework Web:** Flask
* **ORM:** SQLAlchemy
* **Banco de Dados:** PostgreSQL (Produção) / SQLite (Dev)

## ⚙️ Arquitetura

### Modelagem de Dados
Utilizei o padrão de **Herança de Classes** criando um `BaseModel`. Isso garante que todas as tabelas tenham `created_at` e `id` padronizados.
O relacionamento entre `Operator` e `OperationLog` é do tipo **1:N**.

## 🚀 Como Executar
```bash
# Instale as dependências
pip install -r requirements.txt

# Execute a aplicação
python src/app.py