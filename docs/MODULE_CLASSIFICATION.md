# Classificação de Módulos ERPNext (Perspectiva de Arquiteto de Produto)

## 1. CORE
Fundação essencial para qualquer operação de ERP genérico.

- **Setup**
  - **Responsabilidade:** Configurações globais, Empresa, Moeda, Usuários, Permissões.
  - **Dependências:** Frappe Framework.
  - **Criticidade:** Alta.
  - **Categoria:** CORE.
- **Accounts (Financeiro)**
  - **Responsabilidade:** Contabilidade (GL), Contas a Pagar/Receber, Faturamento, Plano de Contas.
  - **Dependências:** Setup.
  - **Criticidade:** Alta.
  - **Categoria:** CORE.
- **Selling (Vendas)**
  - **Responsabilidade:** Gestão de Clientes, Orçamentos, Pedidos de Venda.
  - **Dependências:** Accounts, Stock.
  - **Criticidade:** Alta.
  - **Categoria:** CORE.
- **Buying (Compras)**
  - **Responsabilidade:** Gestão de Fornecedores, Pedidos de Compra, Recebimento.
  - **Dependências:** Accounts, Stock.
  - **Criticidade:** Alta.
  - **Categoria:** CORE.
- **Stock (Estoque)**
  - **Responsabilidade:** Itens, Armazéns, Movimentações, Inventário.
  - **Dependências:** Setup.
  - **Criticidade:** Alta.
  - **Categoria:** CORE.

## 2. EXTENSÕES
Adicionam valor operacional, mas não são o motor primário do MVP genérico.

- **CRM**
  - **Responsabilidade:** Leads, Oportunidades, Campanhas.
  - **Dependências:** Selling.
  - **Criticidade:** Média.
  - **Categoria:** EXTENSÃO.
- **Projects**
  - **Responsabilidade:** Projetos, Tarefas, Timesheets.
  - **Dependências:** Selling, Accounts.
  - **Criticidade:** Média.
  - **Categoria:** EXTENSÃO.
- **Support**
  - **Responsabilidade:** Chamados (Issues), SLAs, Base de Conhecimento.
  - **Dependências:** Selling.
  - **Criticidade:** Média.
  - **Categoria:** EXTENSÃO.
- **Assets**
  - **Responsabilidade:** Gestão de Ativos Imobilizados, Depreciação.
  - **Dependências:** Accounts.
  - **Criticidade:** Baixa.
  - **Categoria:** EXTENSÃO.
- **Portal**
  - **Responsabilidade:** Interface self-service para clientes e fornecedores.
  - **Dependências:** Core.
  - **Criticidade:** Baixa.
  - **Categoria:** EXTENSÃO.

## 3. ESPECIALIZAÇÕES
Funcionalidades para nichos específicos.

- **Manufacturing**
  - **Responsabilidade:** BOM, Produção, Planejamento de Materiais (MRP).
  - **Dependências:** Stock, Buying.
  - **Criticidade:** Baixa (para o genérico).
  - **Categoria:** ESPECIALIZAÇÃO.
- **Quality Management**
  - **Responsabilidade:** Inspeções de Qualidade, Metas, Revisões.
  - **Dependências:** Core.
  - **Criticidade:** Baixa.
  - **Categoria:** ESPECIALIZAÇÃO.
- **Telephony**
  - **Responsabilidade:** Integração com chamadas de voz.
  - **Dependências:** CRM, Support.
  - **Criticidade:** Baixa.
  - **Categoria:** ESPECIALIZAÇÃO.
- **POS (Ponto de Venda)**
  - **Responsabilidade:** Interface de varejo físico.
  - **Dependências:** Selling, Stock.
  - **Criticidade:** Baixa (pode ser emulado por Sales Order no MVP).
  - **Categoria:** ESPECIALIZAÇÃO.
- **Subscriptions**
  - **Responsabilidade:** Cobrança recorrente.
  - **Dependências:** Accounts.
  - **Criticidade:** Baixa.
  - **Categoria:** ESPECIALIZAÇÃO.

## 4. REGIONAIS
Conformidade legal e fiscal por país.

- **Regional Brazil**
  - **Responsabilidade:** Impostos brasileiros (ICMS, IPI, etc), NF-e.
  - **Dependências:** Accounts.
  - **Criticidade:** Alta (localmente).
  - **Categoria:** REGIONAL.
- **Regional Italy**
  - **Responsabilidade:** E-invoicing, conformidade fiscal italiana.
  - **Dependências:** Accounts.
  - **Criticidade:** Alta (localmente).
  - **Categoria:** REGIONAL.
