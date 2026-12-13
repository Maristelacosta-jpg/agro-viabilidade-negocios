import os
import hashlib
import numpy as np
import pandas as pd

os.makedirs("data", exist_ok=True)
np.random.seed(42)

def anonimizar_documento(doc: str) -> str:
    return hashlib.sha256(doc.encode()).hexdigest()[:16]

n_registros = 120
municipios = ["Cascavel", "Londrina", "Maringá", "Ponta Grossa", "Toledo", "Guarapuava"]
culturas = ["Soja", "Milho", "Trigo"]

dados = []
for i in range(1, n_registros + 1):
    doc_original = f"000.111.{i:03d}-99"
    cultura = np.random.choice(culturas, p=[0.5, 0.35, 0.15])
    area_ha = np.round(np.random.uniform(25, 350), 1)
    chuva_mm = np.round(np.random.uniform(450, 1100), 1)
    investimento_ha = np.round(np.random.uniform(2800, 5500), 2)
    certificacao_esg = np.random.choice(["Conforme", "Em Análise", "Alerta Ambiental"], p=[0.75, 0.18, 0.07])

    base = 62 if cultura == "Soja" else (115 if cultura == "Milho" else 52)
    fator_chuva = (chuva_mm - 700) * 0.025
    fator_inv = (investimento_ha - 3500) * 0.004
    ruido = np.random.normal(0, 4.5)
    produtividade_sc_ha = max(20, np.round(base + fator_chuva + fator_inv + ruido, 1))

    preco_saca = 128.0 if cultura == "Soja" else (62.0 if cultura == "Milho" else 74.0)
    receita_total = np.round(area_ha * produtividade_sc_ha * preco_saca, 2)
    custo_total = np.round(area_ha * investimento_ha, 2)

    dados.append({
        "id_talhao": f"TAL-{i:04d}",
        "produtor_hash_lgpd": anonimizar_documento(doc_original),
        "municipio": np.random.choice(municipios),
        "cultura": cultura,
        "area_hectares": area_ha,
        "precipitacao_mm": chuva_mm,
        "investimento_por_ha": investimento_ha,
        "produtividade_sc_ha": produtividade_sc_ha,
        "custo_total_brl": custo_total,
        "receita_estimada_brl": receita_total,
        "margem_liquida_brl": np.round(receita_total - custo_total, 2),
        "status_esg": certificacao_esg
    })

df = pd.DataFrame(dados)
df.to_csv("data/safra_tratada.csv", index=False)
print("Base gerada com sucesso em data/safra_tratada.csv!")
