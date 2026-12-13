# AgroViabilidade — Inteligência Comercial e Viabilidade Técnico-Econômica Agro

Plataforma analítica desenvolvida para apoiar **Projetistas Agro e Executivos de Desenvolvimento de Negócios** na estruturação de propostas comerciais B2B, cálculo de viabilidade financeira (ROI e Payback) e relacionamento consultivo com produtores rurais e cooperativas.

## Objetivo de Negócio
Transformar dados agronômicos, climáticos e financeiros em argumentos comerciais claros durante negociações remotas ou presenciais, demonstrando o retorno financeiro por hectare e a conformidade socioambiental (ESG/LGPD) de cada projeto.

## Principais Funcionalidades
- **Simulador de Viabilidade Financeira (CAPEX/OPEX):** Cálculo automatizado de receita incremental, ROI na primeira safra e Payback para embasar negociações B2B.
- **Gerador de Proposta Executiva:** Criação instantânea de resumo técnico-comercial personalizado por cultura e área (hectares) para apresentação a clientes e cooperativas.
- **Diagnóstico Regional & Rastreabilidade ESG:** Análise de 120 talhões nos principais polos produtores do Paraná (Campos Gerais, Oeste e Norte), monitorando indicadores ambientais.
- **Modelo Preditivo de Produtividade (Machine Learning):** Regressão linear multivariada (`Scikit-Learn`) para estimar sacas/hectare com base no regime pluviométrico e investimento em insumos.
- **Governança de Dados e LGPD:** Anonimização de documentos cadastrais via hash criptográfico (`SHA-256`) e trilha de auditoria de consultas.

## Tecnologias e Metodologias Aplicadas
- **Linguagem & Dados:** Python, Pandas, NumPy
- **Inteligência Preditiva:** Scikit-Learn
- **Visualização & Interface:** Streamlit, Plotly
- **Gestão e Governança:** Gestão de Processos (BPM), Indicadores de Desempenho (KPIs), Governança de TI e Privacy by Design (LGPD)

## Como Executar Localmente
```bash
git clone https://github.com
cd agro-viabilidade-negocios
pip install -r requirements.txt
streamlit run app.py
```
