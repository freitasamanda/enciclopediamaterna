# Critérios de Avaliação, Fator de Impacto e Ranking (0 a 100 pontos)

Use esta rubrica para pontuar e ordenar de **#1 a #10** as candidatas mais relevantes para publicação na **Enciclopédia Materna**.

## Rubrica de Pontuação (Total: 100 pontos)

| Dimensão | Peso | Critérios de Pontuação |
| :--- | :---: | :--- |
| **1. Força da Evidência / Metodologia** | **30 pts** | **26–30**: Diretriz clínica baseada em evidências (OMS/SBP com metodologia GRADE ou equivalente), Revisão Sistemática com Metanálise, Revisão Cochrane.<br>**20–25**: Ensaio Clínico Randomizado (ECR) bem conduzido ou Revisão Sistemática sem metanálise.<br>**14–19**: Estudo de Coorte Prospectivo amplo, estudo populacional nacional (ex.: ENANI, PIPAS) ou Revisão de Escopo robusta.<br>**8–13**: Estudo transversal amplo, caso-controle ou estudo qualitativo rigoroso sobre vivência materna/parental.<br>**0–7**: Relato de caso, opinião sem evidência empírica ou revisão narrativa fraca (evitar incluir no Top 10). |
| **2. Prestígio da Fonte / Fator de Impacto** | **20 pts** | **16–20**: Periódico Q1 de alto impacto na área (*The Lancet*, *NEJM*, *BMJ*, *JAMA*, *JAMA Pediatrics*, *Pediatrics*, *Cochrane Database of Systematic Reviews*, *AJOG*, *The Lancet Child & Adolescent Health*) **OU** diretriz/documento oficial da **OMS**, **OPAS** ou **SBP**.<br>**10–15**: Periódico internacional ou latino-americano revisado por pares bem indexado (Q1/Q2 em pediatria, obstetrícia, nutrição, saúde pública ou psicologia do desenvolvimento).<br>**5–9**: Periódico indexado de menor impacto (Q3/Q4) com revisão por pares. |
| **3. Aplicabilidade Prática para Mães e Pais** | **25 pts** | **21–25**: Orienta diretamente decisões cotidianas de cuidado, desmistifica crenças prejudiciais comuns ou embasa direitos da gestante/lactante/criança.<br>**13–20**: Relevante para compreensão do tema pelas famílias, embora mais voltado a políticas de saúde ou prática clínica.<br>**0–12**: Muito técnico/laboratorial/básico sem tradução prática clara para parentalidade. |
| **4. Alinhamento Editorial e Atualidade** | **15 pts** | **12–15**: Forte alinhamento com parentalidade baseada em evidências e perspectiva respeitosa/feminista do site + contribuição atualizada dentro da janela temporal escolhida.<br>**6–11**: Alinhamento moderado ou atualização incremental de consenso já consolidado.<br>**0–5**: Baixo alinhamento com a proposta do site. |
| **5. Preenchimento de Lacunas no Site** | **10 pts** | **8–10**: Contribui para categorias com poucas referências hoje (*Telas*, *Primeiros Socorros e Emergências*, *Desfralde e Higiene Natural*, *Natureza e Consumo*, *Puerpério* em *Parto e Gravidez*, *Nutrição* ou *Sono*).<br>**4–7**: Amplia ou atualiza categorias já moderadamente povoadas (*Bicos Artificiais*, *Desmame*, *Parto*, *Psicologia Infantil*).<br>**1–3**: Categoria já bastante populada (*Amamentação*) — ainda pode entrar no topo se a evidência for excepcional! |

## Guia de Verificação do Fator de Impacto (IF)

1. **Artigos em Periódicos Científicos**:
   - Pesquise via `search_web` pelo nome exato do periódico + `"Journal Impact Factor"` / `"Clarivate"` / `"JCR"` mais recente disponível.
   - Informe sempre o **valor e o ano de referência** (ex.: `IF 6,2 (JCR 2024)` ou `IF 98,4 (JCR 2024)`).
   - Quando usar o OpenAlex, verifique também `summary_stats.2yr_mean_citedness` do `source` como checagem cruzada. Se o JCR oficial não estiver confirmado publicamente, informe explicitamente: `2yr_mean_citedness OpenAlex: X,XX (proxy de IF; JCR oficial não confirmado publicamente)`.
   - **Nunca estime nem invente um número de Fator de Impacto.** Se não for possível verificar, declare `Não confirmado nas fontes consultadas`.
2. **Documentos Oficiais (OMS, OPAS, SBP, Ministério da Saúde)**:
   - Esses documentos não são periódicos indexados no Clarivate JCR.
   - Registre explicitamente: `Documento oficial / Diretriz clínica (não indexado no JCR — autoridade máxima institucional)`.
   - Na pontuação da Dimensão 2, eles recebem nota equivalente ao estrato máximo (16–20 pts) quando forem diretrizes oficiais ou documentos científicos formais dos departamentos científicos da SBP / guidelines da OMS.

## Critérios de Exclusão (Filtro de Qualidade)

Não inclua no Top 10:
- Preprints não revisados por pares (bioRxiv/medRxiv sem publicação revisada), salvo se explicitamente pedido pelo usuário.
- Estudos financiados por indústria de fórmulas infantis, bicos artificiais ou produtos infantis com claro conflito de interesse editorial.
- Estudos exclusivamente em modelos animais ou in vitro sem evidência clínica em humanos.
- Artigos retratados ou corrigidos por falha metodológica grave.
- Referências cujo link/DOI já conste no inventário gerado por `inventory_refs.py`.
