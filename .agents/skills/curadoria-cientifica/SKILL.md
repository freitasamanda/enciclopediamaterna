---
name: curadoria-cientifica
description: >-
  Curadoria automatizada de evidências científicas sobre maternidade, parto,
  puerpério e infância para o site Enciclopédia Materna. Use esta skill sempre
  que o usuário pedir para buscar novos artigos científicos, diretrizes da OMS
  ou documentos da Sociedade Brasileira de Pediatria (SBP), gerar um ranking
  das 10 principais referências com fator de impacto e metodologia, ou atualizar
  as listas de referências em Markdown (_posts/*.md) após aprovação.
---

# Curadoria Científica — Enciclopédia Materna

Esta skill automatiza a busca, triagem crítica, ranqueamento e publicação de novas evidências científicas nos arquivos Markdown do site **Enciclopédia Materna** (Jekyll + Minimal Mistakes).

## Regras Inegociáveis

1. **Aprovação humana obrigatória**: NUNCA edite, adicione ou remova conteúdo de `_posts/*.md` antes de apresentar o relatório Top 10 e receber aprovação explícita do usuário indicando quais referências publicar.
2. **Janela temporal escolhida pelo usuário**: Nunca assuma um recorte de datas fixo sem permissão. Se o usuário não informar o período desejado no pedido inicial, pergunte antes de iniciar as buscas (ex.: últimos 12 meses, últimos 2 anos, últimos 5 anos, ou período específico).
3. **Zero fabricação de dados**: Nunca invente URLs, DOIs, PMIDs, Fatores de Impacto, anos de publicação ou trechos literais. Todo link, número e citação deve vir diretamente de resultados verificados nas buscas.
4. **Deduplicação obrigatória**: Sempre execute o inventário do repositório antes de montar o Top 10 para garantir que nenhuma referência já publicada no site seja recomendada novamente.
5. **Puerpério em Parto e Gravidez**: Referências de pós-parto/puerpério pertencem ao arquivo `_posts/2023-10-27-parto-gravidez.md` (não criar arquivo separado salvo instrução explícita do usuário).
6. **Crédito neutro de tradução**: Para trechos traduzidos do inglês ou de outros idiomas, use exatamente o rótulo `Trecho em tradução livre:` antes dos blockquotes.

---

## Fluxo de Execução

### Etapa 1 — Alinhar escopo e janela temporal

1. Verifique se o usuário já informou:
   - **Janela temporal desejada** (obrigatório confirmar antes de buscar; ex.: 2024–2026, últimos 12 meses, etc.).
   - **Recorte temático** (busca geral nos eixos maternidade/parto/puerpério/infância ou tema específico como amamentação, sono, telas, parto, nutrição, etc.).
2. Se a **janela temporal** não tiver sido informada, pergunte de forma breve e direta (sem começar a busca antes da resposta). Caso o tema também esteja aberto, ofereça a opção de busca geral ou foco em temas específicos (especialmente os com mais lacunas no site).

### Etapa 2 — Inventário de deduplicação no repositório

Execute o script de inventário para listar URLs, DOIs, títulos e contagem atual por arquivo:

```powershell
python .agents/skills/curadoria-cientifica/scripts/inventory_refs.py
```

Consulte [mapeamento-arquivos.md](./references/mapeamento-arquivos.md) para entender o escopo de cada um dos 11 arquivos temáticos e priorizar áreas com lacunas.

### Etapa 3 — Busca multi-fonte em paralelo

Execute buscas combinadas respeitando a janela temporal escolhida pelo usuário:

1. **PubMed** (priorizar revisões sistemáticas, metanálises, diretrizes clínicas e ensaios clínicos randomizados):
   - Use a skill instalada `pubmed-database` (com filtros de data `[dp]` e tipo de publicação `"Systematic Review"[pt]`, `"Meta-Analysis"[pt]`, `"Practice Guideline"[pt]`, `"Randomized Controlled Trial"[pt]`). No Windows, se `uv` ainda não estiver no `PATH` da sessão atual, execute via `python -m uv` ou adicione `$(python -c "import sysconfig; print(sysconfig.get_path('scripts', 'nt_user'))")` ao `$env:PATH`.
   - Use diretórios temporários em `tmp_curadoria/` para não poluir a raiz do projeto.
   - *Fallback*: se `uv`/API do PubMed estiver indisponível no ambiente, busque via `search_web` usando `site:pubmed.ncbi.nlm.nih.gov` e `site:pmc.ncbi.nlm.nih.gov`.
2. **OpenAlex e Europe PMC / Cochrane / SciELO**:
   - Use a skill `literature-search-openalex` para encontrar artigos recentes de alto impacto/citações, resolver DOIs e coletar métricas do periódico (`2yr_mean_citedness`).
   - Use `literature-search-europepmc` ou `search_web` (`site:cochranelibrary.com`, `site:scielo.br`) para revisões Cochrane e estudos brasileiros relevantes.
3. **Organização Mundial da Saúde (OMS / OPAS)**:
   - Use `search_web` com `site:who.int` e `site:paho.org` filtrando por diretrizes (*guidelines*), recomendações clínicas e atualizações sobre parto, puerpério, aleitamento, alimentação complementar, sono, desenvolvimento e saúde infantil no período solicitado.
4. **Sociedade Brasileira de Pediatria (SBP)**:
   - Use `search_web` com `site:sbp.com.br` buscando *Documentos Científicos*, *Manuais de Orientação*, *Notas de Alerta* e *Pediatria para Famílias* publicados na janela temporal definida.

Descarte imediatamente qualquer candidato já presente no inventário da Etapa 2, bem como preprints não revisados por pares, editoriais opinativos sem dados ou estudos com conflito de interesse comercial evidente (ex.: patrocínio da indústria de fórmulas infantis).

### Etapa 4 — Verificação do Fator de Impacto, Ranking Top 10 e Relatório

Consulte [criterios-ranking.md](./references/criterios-ranking.md) para aplicar a pontuação de **0 a 100 pontos** e ordenar as **10 melhores referências**.

- **Fator de Impacto (IF)**:
  - Para artigos em periódicos científicos: verifique o **Journal Impact Factor (JCR / Clarivate)** mais recente via `search_web` (informando sempre o ano de referência, ex.: `IF 98,4 — JCR 2024`). Complemente com o `2yr_mean_citedness` do OpenAlex quando o JCR não estiver publicamente confirmado, deixando explícita qual métrica está sendo informada.
  - Para documentos oficiais (OMS, OPAS, SBP, Ministério da Saúde): informe explicitamente `Documento oficial / Diretriz clínica (não indexado no JCR — autoridade institucional máxima)`.
- **Diversidade de fontes**: Em buscas gerais, busque compor o Top 10 com equilíbrio entre artigos científicos de alto impacto (PubMed/OpenAlex/Cochrane) e diretrizes oficiais recentes da **OMS** e da **SBP** (desde que existam novidades relevantes na janela solicitada).

Apresente o resultado em português claro com:

1. **Tabela Comparativa Top 10**: colunas `Rank`, `Nota (/100)`, `Título`, `Periódico / Fonte`, `Fator de Impacto`, `Metodologia` e `Arquivo de Destino`.
2. **Fichas Detalhadas (#1 a #10)**: para cada referência, inclua obrigatoriamente:
   - **Posição no Ranking e Nota de Relevância** (com breve justificativa da pontuação)
   - **Título** (original + tradução para português se em inglês) e **Link direto** clicável
   - **Periódico / Fonte e Ano**
   - **Fator de Impacto** (ou status institucional oficial)
   - **Metodologia** (desenho do estudo, amostra/nº de estudos incluídos, população)
   - **Principais achados e recomendações** (objetivos e práticos para mães e pais)
   - **Arquivo Markdown sugerido** em `_posts/`
3. **Pedido explícito de aprovação**: Pergunte ao usuário quais números deseja aprovar (ex.: *"Quais referências você aprova para adicionarmos ao site? Pode responder pelos números e me avisar se quiser mudar o arquivo de destino de alguma delas."*).

**PARE AQUI e aguarde a resposta do usuário.**

### Etapa 5 — Publicação nos arquivos Markdown aprovados e Validação

Somente após receber a aprovação do usuário:

1. Leia [formato-markdown.md](./references/formato-markdown.md) para seguir o template exato.
2. Para cada referência aprovada:
   - Obtenha o texto completo aberto (via PMC/Europe PMC/página oficial da OMS ou SBP) ou o resumo oficial detalhado para extrair **trechos fiéis** com as principais recomendações. Nunca invente citações.
   - Leia o final do arquivo `_posts/*.md` de destino para preservar quebras de linha e estilo local.
   - Adicione a referência ao final do arquivo seguindo o formato:
     - `## [Título](URL)` (alimenta automaticamente o sumário lateral `toc: true`)
     - Citação bibliográfica completa (para artigos científicos)
     - `Trecho em tradução livre:` (apenas quando traduzido de outro idioma)
     - Blocos `> 💬 *"..."*` com os principais trechos/recomendações
3. Remova eventuais arquivos temporários em `tmp_curadoria/` ao finalizar.
4. Execute o validador nos arquivos modificados:

```powershell
python .agents/skills/curadoria-cientifica/scripts/validate_markdown.py _posts/<arquivo-modificado>.md
```

5. Reporte ao usuário o resumo das inserções realizadas, com links clicáveis para cada arquivo atualizado e o resultado da validação.
