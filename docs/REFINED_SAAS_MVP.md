# Refinamento Arquitetural: SaaS Genérico Minimalista (Inspirado no ERPNext)

Esta análise refina a estrutura do ERPNext para um MVP realista de um SaaS genérico, focando em gestão operacional simples e isolando a complexidade de um ERP completo para fases futuras.

---

## 1. Classificação de Itens e Justificativas

### 1.1 CORE MVP (Indispensável para Operar)

| Item | Por que entra no MVP? | Risco de colocar cedo | Como isolar |
| :--- | :--- | :--- | :--- |
| **Company/Tenant** | Necessário para isolamento de dados e identidade do cliente. | Baixo. Essencial. | Centralizado no serviço de provimento. |
| **User/Role** | Controle de acesso básico e responsabilidades. | Complexidade de permissões. | Usar roles fixos e simples inicialmente. |
| **Customer** | Quem compra. Base de qualquer venda. | Nenhum. | Manter apenas campos de contato. |
| **Supplier** | De quem se compra itens ou insumos. | Nenhum. | Tratar como "Party" genérico. |
| **ProductOrService** | O que está sendo vendido ou prestado. | Tentar suportar variantes complexas. | Tratar como registro único com tipo (Item/Serviço). |
| **Quote** | Proposta comercial, fase pré-venda. | Excesso de termos contratuais. | Focar no preço e itens. |
| **Order** | O compromisso da venda ou ordem de serviço. | Ciclo de vida complexo. | Status simples: Aberto, Pago, Cancelado. |
| **OrderItem** | Detalhamento do que compõe o Pedido. | Nenhum. | Link simples entre Order e Product. |
| **Payment** | Registro de entrada/saída de dinheiro (Caixa). | Integração bancária/conciliação. | Registro manual de transação financeira simples. |
| **SimpleStockMovement** | Entrada e saída simples de estoque (Qtd). | Valorização (FIFO/LIFO) e lotes. | Apenas incremento/decremento de saldo. |
| **Dashboard** | Visibilidade mínima de saúde do negócio. | BI complexo. | KPIs básicos: Total vendas, saldo caixa, top itens. |

### 1.2 CORE FUTURO (Isolamento Estratégico)

| Item | Por que fica fora do MVP? | Risco de colocar cedo | Como isolar |
| :--- | :--- | :--- | :--- |
| **Accounts / GL** | Contabilidade de partida dobrada é extremamente complexa. | Paralisia por complexidade fiscal/contábil. | Manter apenas registro de "Pagamentos" no CORE. |
| **Sales/Purchase Invoice** | Faturamento fiscal exige regras de impostos pesadas. | Dependência de legislação (Brasil, etc). | Usar o "Order" como documento de cobrança simples. |
| **Purchase Order (Completo)** | Fluxo de suprimentos avançado não é essencial no dia 1. | Excesso de burocracia para o pequeno. | Substituir por registro direto de compra/pagamento. |
| **Warehouse Avançado** | Múltiplos depósitos, endereçamento e transferências. | Dificulta a usabilidade inicial. | Assumir um único depósito virtual por tenant. |
| **Stock Ledger Entry** | Rastreabilidade total e valorização contábil de estoque. | Performance e complexidade de estorno. | Usar apenas um campo `total_qty` no Item por enquanto. |
| **Workflow Engine** | Automação de estados customizáveis. | Sobrecarga de configuração para o usuário. | Usar estados fixos (Hardcoded) no código. |
| **Reporting Framework** | Motor de relatórios dinâmicos. | Custo de desenvolvimento alto. | Criar 3 ou 4 consultas fixas (Queries) úteis. |
| **Custom Field Engine** | Capacidade de mudar o esquema do banco dinamicamente. | Risco de instabilidade e complexidade técnica. | Usar campos genéricos fixos (extra_info_1, etc). |

### 1.3 EXTENSÕES (Valor Adicional)
- **CRM Avançado**: Funis complexos, integração com e-mail, automação de marketing.
- **Projects**: Gantt, gestão de tarefas complexas, custo por projeto.
- **Support**: Tickets de suporte, base de conhecimento, SLAs.
- **Portal**: Área do cliente para auto-atendimento.
- **Assets**: Controle de ativos imobilizados e depreciação.

### 1.4 ESPECIALIZAÇÕES (Nichos)
- **POS**: Interface de frente de caixa rápida para varejo físico.
- **Manufacturing**: Explosão de materiais (BOM), ordens de produção.
- **Subscriptions**: Gestão de recorrência e planos.
- **Telephony**: Integração CTI.
- **Quality Management**: Planos de inspeção e conformidade.

### 1.5 REGIONAIS/FISCAIS (Legislação Local)
- **Brazil Fiscal**: NF-e, NFS-e, SPED.
- **Tributação Local**: Cálculo automático de ICMS, PIS, COFINS, ISS.
- **Internacional**: E-invoicing (Itália), VAT (UAE), Tax (Saudi Arabia).

---

## 2. Escopo do MVP vs. Fora do MVP

### 2.1 Escopo Final do MVP (Realista)
- Cadastro de Clientes e Fornecedores simplificado.
- Catálogo de Produtos e Serviços com controle de preço.
- Emissão de Orçamentos e registro de Pedidos de Venda/Serviço.
- Registro manual de Pagamentos (Recebimentos e Gastos).
- Controle de estoque simplificado (Entrada/Saída/Saldo atual).
- Painel de controle com faturamento e saldo de caixa mensal.

### 2.2 Escopo Explicitamente FORA do MVP
- **Contabilidade (GL)**: Nada de débito e crédito, apenas fluxo de caixa simples.
- **Emissão Fiscal**: Sem NF-e ou integrações com prefeituras/SEFAZ.
- **Workflow Customizado**: Estados de documentos são fixos.
- **Multi-armazém**: Um negócio, um estoque.

---

## 3. Roadmap em 3 Fases

- **Fase 1 (Gestão Operacional)**: Foco em CORE MVP. Resolver a dor do "caderno" ou da "planilha". Vender, receber e entregar.
- **Fase 2 (Inteligência e Expansão)**: Introduzir Reporting Framework, Custom Fields simples e CRM básico. Permitir que o usuário entenda melhor seu histórico.
- **Fase 3 (ERP e Compliance)**: Introduzir Accounts/GL, Invoice Fiscal (Regional) e Workflow Engine. Preparar o negócio para escala e obrigações legais.

---

## 4. Modelo Conceitual Mínimo (Entidades)

1. **Company**: Root da conta (Nome, CNPJ/CPF, Logo).
2. **User**: Usuário do sistema (Nome, E-mail, Senha, Role).
3. **Customer**: Cliente (Nome, Contato, Endereço).
4. **Supplier**: Fornecedor (Nome, Contato, Tipo de Item).
5. **Product**: Item comercializável (Nome, Preço de Venda, Custo, Qtd Atual).
6. **Quote**: Proposta (Data, Cliente, Validade, Itens).
7. **Order**: Pedido/OS (Data, Cliente, Status, Itens, Valor Total).
8. **OrderItem**: Linha do pedido (Produto, Qtd, Preço Unitário, Total).
9. **Payment**: Transação Financeira (Data, Valor, Tipo [Entrada/Saída], Referência [Order]).
10. **Dashboard_KPI**: Agregadores de dados (Receita, Despesa, Saldo, Itens Críticos).

---

## 5. Fluxo Operacional Principal

**Cliente**
  → **Orçamento** (Proposta aceita?)
  → **Pedido/OS** (Execução e entrega)
  → **Pagamento** (Registro no financeiro simplificado)
  → **Movimento de Estoque** (Baixa automática ou manual de itens)
  → **Dashboard** (Reflexo imediato nos indicadores)
