🌾 AgroViabilidade — Inteligência Comercial e Viabilidade Técnico-Econômica Agro

🔗 Acesse a Aplicação Interativa Online (Streamlit Cloud) (substitua pelo seu link gerado no deploy)
Plataforma analítica desenvolvida para apoiar Projetistas Agro e Executivos de Desenvolvimento de Negócios na estruturação de propostas comerciais B2B, análise de viabilidade econômica (ROI e Payback) e relacionamento consultivo com produtores rurais e cooperativas.

🎯 Problema de Negócio

No agronegócio, estruturar projetos de tecnologia, manejo ou expansão produtiva exige traduzir variáveis agronômicas e climáticas em retorno financeiro claro por hectare. Produtores e cooperativas precisam visualizar rapidamente o investimento inicial (CAPEX), o custo operacional (OPEX), o tempo de retorno e a conformidade socioambiental antes de fechar negócio.
O AgroViabilidade resolve esse desafio centralizando simulação financeira, análise regional e governança de dados em uma interface executiva pronta para apresentações comerciais remotas ou presenciais.

🚀 Principais Funcionalidades

• 1. Simulador de Viabilidade Econômica (CAPEX / OPEX): Cálculo automatizado de receita adicional por safra, ROI (%) na primeira safra e Payback estimado por cultura e área (hectares).
• 2. Gerador de Proposta Comercial B2B: Criação instantânea de resumo executivo padronizado e pronto para envio a clientes, consultores e cooperativas.
• 3. Diagnóstico Regional e Rastreabilidade ESG: Análise de 120 talhões distribuídos nos principais polos produtores do Paraná (Campos Gerais, Oeste e Norte), monitorando produtividade (sacas/ha) e conformidade ambiental.
• 4. Modelo Preditivo de Safra (Machine Learning): Regressão linear multivariada (Scikit-Learn) para estimar a produtividade com base no regime pluviométrico (mm) e investimento em insumos (R$/ha).
• 5. Governança de Dados e Conformidade LGPD: Anonimização de identificadores cadastrais (CPF/CNPJ) via hash criptográfico (SHA-256) e trilha de auditoria com registro de data e hora das consultas.

🛠️ Arquitetura e Tecnologias

Mostrar código
Baixar SVG do diagrama
• Linguagem & Engenharia de Dados: Python 3.11+, Pandas, NumPy
• Inteligência Preditiva: Scikit-Learn (LinearRegression)
• Visualização & Interface Web: Streamlit, Plotly
• Gestão & Governança: Gestão de Processos (BPM), Indicadores de Desempenho (KPIs), Governança de TI e Privacy by Design (LGPD)

💻 Como Executar Localmente

1. Clone o repositório:bash
git clone https://github.com/Maristelacosta-jpg/agro-viabilidade-negocios.git
cd agro-viabilidade-negocios
Use o código com cuidado.
2. Instale as dependências:bash
python -m pip install -r requirements.txt
Use o código com cuidado.
3. Execute a aplicação:bash
python -m streamlit run app.py
Use o código com cuidado.
(A base de dados data/safra_tratada.csv é gerada automaticamente na primeira execução).

👩‍💼 Autoria

Maristela Aparecida Costa
Sistemas de Informação | Gestão de Projetos, Processos de Negócios (BPM), BI & Governança de Dados
📍 Curitiba, Paraná — Brasil
🔗 GitHub
