# Resumo para Novo SaaS Genérico

Para construir um SaaS genérico inspirado no ERPNext capaz de atender múltiplos nichos (restaurante, oficina, academia, imobiliária, marketplace e serviços), os componentes mínimos seriam:

## 10 Entidades Centrais
1. **Company**: Identidade jurídica/operacional da conta (Multi-tenant/Multi-company).
2. **User**: Autenticação, perfis e permissões.
3. **Party (Customer/Supplier)**: Entidades com quem se faz transações (Polimorfismo).
4. **Item**: Produto ou serviço comercializável.
5. **Account**: Representação no plano de contas (Financeiro).
6. **Transaction (Order/Invoice)**: O registro do compromisso e do fato gerador.
7. **Payment**: O fluxo financeiro real (Cash flow).
8. **Warehouse**: Local físico ou virtual de custódia.
9. **Stock Ledger Entry**: Histórico de movimentação de bens/serviços.
10. **Custom Field/Meta**: Capacidade de estender o modelo para cada nicho sem mudar o código.

## 10 Módulos Mínimos
1. **Identity & Access Management (IAM)**: Gestão de quem acessa o quê.
2. **Global Settings (Setup)**: Configurações de país, moeda e preferências.
3. **General Ledger (GL)**: Motor contábil centralizado.
4. **Accounts Receivable (AR)**: Gestão de faturamento e cobrança.
5. **Accounts Payable (AP)**: Gestão de compras e pagamentos.
6. **Unified Sales (CRM/Selling)**: Fluxo simplificado de proposta a pedido.
7. **Inventory Management**: Controle de saldo e valorização de itens.
8. **Workflow Engine**: Automação de status e aprovações.
9. **Reporting Framework**: Motor de geração de relatórios e dashboards.
10. **Localization Engine (Hooks)**: Ponto de entrada para regras fiscais/regionais.
