# Padrão de Formatação Markdown — Enciclopédia Materna

Todas as novas referências adicionadas aos arquivos `_posts/*.md` devem seguir rigorosamente a convenção visual e estrutural abaixo para manter consistência com o tema Jekyll (*Minimal Mistakes*) e gerar entradas limpas no sumário lateral (`toc: true`).

## Regras Estruturais Gerais

1. **Sempre usar cabeçalho H2 (`##`) com link direto**: cada entrada começa com `## [Título](URL)`. O Kramdown usa os H2 para gerar o menu *"Neste artigo"*.
2. **Não modificar o frontmatter YAML** nem o conteúdo existente acima da nova entrada (exceto se o usuário pedir explicitamente alguma correção).
3. **Separar blocos com uma linha em branco** antes do `##`, após a citação bibliográfica, após a nota de tradução e entre cada blockquote `> 💬`.
4. **Usar exatamente o emoji e itálico padrão nos trechos**:
   - Padrão: `> 💬 *"Trecho fiel com a recomendação ou achado principal..."*`
   - Garanta que cada `*` de abertura tenha seu `*` de fechamento no mesmo parágrafo (sem quebras de linha soltas no meio de um itálico).
   - Evite usar `*` literal dentro do texto em itálico (para dar destaque interno dentro de um trecho em itálico, feche/reabra corretamente ou use **negrito** apenas quando a sintaxe ficar limpa e balanceada).
5. **Links verificados**:
   - Preferir DOI oficial (`https://doi.org/...`), URL do PubMed (`https://pubmed.ncbi.nlm.nih.gov/<pmid>/`), página oficial da OMS (`https://www.who.int/...`) ou página/PDF oficial da SBP (`https://www.sbp.com.br/...`).
   - Se a URL contiver parênteses (ex.: `S1751-4851(15)30538-9`), codifique como `%28` e `%29` para não quebrar o link Markdown.
6. **Fidelidade aos trechos**:
   - Os blockquotes devem refletir fielmente recomendações, conclusões ou achados presentes no texto original/resumo oficial.
   - Use `[...]` para indicar supressão entre frases do texto original.
   - Inclua entre **1 e 4 trechos** objetivos e de alto valor prático para mães e pais.

---

## Templates Oficiais

### Template A — Artigo Científico Internacional (em Inglês)

```markdown
## [Original Article Title (Título traduzido para o português)](https://doi.org/10.xxxx/xxxxx)

SOBRENOME, Nome et al. Original Article Title. Nome do Periódico, v. X, n. Y, p. Z-W, ANO. DOI: 10.xxxx/xxxxx.

Trecho em tradução livre:

> 💬 *"Primeiro trecho com o principal achado ou recomendação clínica traduzido fielmente do estudo."*

> 💬 *"Segundo trecho com conclusões práticas relevantes para famílias e profissionais de saúde."*
```

### Template B — Artigo Científico em Português (SciELO, revistas brasileiras, etc.)

```markdown
## [Título do Artigo em Português](https://www.scielo.br/...)

SOBRENOME, Nome et al. Título do Artigo em Português. Nome do Periódico, v. X, n. Y, p. Z-W, ANO.

> 💬 *"Trecho literal relevante com os principais achados ou recomendações do artigo."*

> 💬 *"Segundo trecho literal com conclusões do estudo."*
```

### Template C — Diretriz ou Documento Oficial (OMS, OPAS, SBP, Ministério da Saúde)

**Quando o documento estiver em português (ex.: SBP, OPAS, Ministério da Saúde, OMS-PT):**

```markdown
## [Título do Documento ou Manual - Sociedade Brasileira de Pediatria](https://www.sbp.com.br/...)

> 💬 *"Trecho literal com a recomendação principal do documento oficial."*

> 💬 *"Segundo trecho literal com orientações práticas para as famílias."*
```

**Quando o documento oficial estiver em inglês (ex.: diretriz da OMS em inglês):**

```markdown
## [OMS - Original Guideline Title (Título traduzido para o português)](https://www.who.int/publications/i/item/...)

Organização Mundial da Saúde (OMS). Original Guideline Title. Genebra: WHO, ANO.

Trecho em tradução livre:

> 💬 *"Trecho traduzido fielmente com a principal recomendação da diretriz."*

> 💬 *"Segundo trecho traduzido com orientações práticas aplicáveis ao cuidado infantil/materno."*
```

---

## Checklist Antes de Salvar

- [ ] A referência não está duplicada no arquivo ou em outro post de `_posts/`.
- [ ] A URL foi verificada nos resultados reais de busca e não possui parênteses não codificados.
- [ ] Para documentos traduzidos, o rótulo usado é exatamente `Trecho em tradução livre:`.
- [ ] Cada blockquote inicia com `> 💬 *"` e termina com `"*`.
- [ ] O arquivo termina com quebra de linha simples e passa sem erros em `validate_markdown.py`.
