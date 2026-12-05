# Mapeamento dos Arquivos de Referências (`_posts/`)

O site **Enciclopédia Materna** organiza suas listas de referências científicas como posts Jekyll em `_posts/` com `categories: [Referências]` e `toc: true` (`toc_label: "Neste artigo"`).

## Arquivos Científicos Alvo (11 arquivos)

| Tema / Arquivo | Tags | Escopo Editorial | Observações / Lacunas |
| :--- | :--- | :--- | :--- |
| `_posts/2023-10-27-amamentacao.md` | `Amamentação` | Manejo clínico da lactação, produção de leite, medicamentos/substâncias na lactação, livre demanda, relactação, ordenha, composição do leite humano, benefícios do aleitamento. | Arquivo mais populado (~19 entradas). |
| `_posts/2023-10-27-bicos-artificiais.md` | `Bicos Artificiais` | Chupetas, mamadeiras, confusão de bicos, impacto em aleitamento, desenvolvimento orofacial, fala, dentição, otite e NBCAL. | ~7 entradas; boas oportunidades de revisões recentes. |
| `_posts/2023-10-27-desfralde-higiene.md` | `Desfralde`, `Higiene Natural` | Desfralde fisiológico/respeitoso, higiene natural, fraldas descartáveis vs. ecológicas, toxicidade de fraldas e cosméticos infantis. | Apenas 4 entradas; excelente oportunidade para evidências pediátricas sobre desfralde e dermatologia infantil. |
| `_posts/2023-10-27-desmame.md` | `Desmame` | Desmame precoce, desmame iatrogênico, contraindicações reais vs. mitos para amamentar, fatores associados ao desmame, desmame gradual/respeitoso. | ~9 entradas. |
| `_posts/2023-10-27-leis.md` | `Leis` | Direitos trabalhistas e legais de gestantes, lactantes, pais e crianças; licença-maternidade/paternidade; direito à amamentação; políticas públicas e estudos de impacto de políticas parentais. | Foco jurídico e políticas públicas brasileiras. |
| `_posts/2023-10-27-natureza-consumo.md` | `Natureza e consumo` | Contato com a natureza na infância, brincar livre ao ar livre, desemparedamento, publicidade infantil e consumismo. | ~5 entradas; ótima abertura para estudos recentes sobre natureza e saúde mental/física infantil. |
| `_posts/2023-10-27-nutricao-desenvolv.md` | `Nutrição e desenvolvimento` | Introdução alimentar, alimentação complementar (6–23 meses), BLW, ultraprocessados, curvas de crescimento, marcos do desenvolvimento neuropsicomotor. | ~7 entradas; alta prioridade para diretrizes recentes da OMS e SBP. |
| `_posts/2023-10-27-parto-gravidez.md` | `Parto`, `Gravidez` | Pré-natal, parto humanizado/fisiológico, taxas de cesárea, prematuridade, intervenções obstétricas, **puerpério e pós-parto** (saúde mental materna, recuperação pós-parto, cuidados neonatais imediatos). | **Puerpério fica agrupado aqui.** ~11 entradas; grande oportunidade para diretrizes recentes da OMS sobre parto e cuidados pós-natais. |
| `_posts/2023-10-27-primeiros-socorros.md` | `Primeiros Socorros e Emergências` | Doenças comuns na infância, alergias (APLV, dermatite atópica), icterícia, febre, vacinação, prevenção de acidentes, engasgo e emergências pediátricas. | **Lacuna forte (apenas 3 entradas).** Priorizar documentos da SBP e OMS. |
| `_posts/2023-10-27-psicologia-infantil.md` | `Psicologia infantil`, `Sono` | Teoria do apego, desenvolvimento socioemocional, disciplina positiva / educação sem violência, **sono infantil**, cama compartilhada segura, prevenção de morte súbita infantil (SIDS). | ~7 entradas; sono infantil e saúde emocional são temas centrais para pais. |
| `_posts/2023-10-27-tela.md` | `Telas` | Exposição a telas na primeira infância, impacto no sono, linguagem, atenção, visão, desenvolvimento cognitivo e recomendações por faixa etária. | **Lacuna crítica (apenas 1 entrada).** Alta relevância para atualizações da SBP, OMS e metanálises recentes. |

## Arquivos que NÃO são alvos desta skill

- Listas de mídia/cultura: `2023-10-27-indicacoes-filmes.md`, `2023-10-27-indicacoes-livros.md`, `2023-10-27-indicacoes-perfis.md`, `2023-10-27-indicacoes-videos.md`.
- Artigos autorais: arquivos com padrão `YYYY-MM-DD-artigo-*.md` ou `2024-04-12-maes-no-espaco-publico.md`.

## Regras de Roteamento de Temas de Fronteira

- **Puerpério / pós-parto** (depressão pós-parto, cuidados pós-natais, recuperação materna, hora dourada): direcionar para `_posts/2023-10-27-parto-gravidez.md`.
- **Sono do bebê e SIDS** (cama compartilhada, treinamento de sono, rotina noturna): direcionar para `_posts/2023-10-27-psicologia-infantil.md`.
- **Contraindicações à amamentação e desmame precoce**: direcionar para `_posts/2023-10-27-desmame.md` (se o foco for manejo/produção/medicamentos/benefícios da lactação, usar `_posts/2023-10-27-amamentacao.md`).
- **Fórmula infantil / marketing de substitutos / NBCAL**: se o foco for bicos/mamadeira/NBCAL, usar `_posts/2023-10-27-bicos-artificiais.md`; se o foco for composição/benefício do leite materno vs. fórmula, usar `_posts/2023-10-27-amamentacao.md`.
- **Vacinação, febre, dermatite, alergias, engasgo e prevenção de acidentes**: direcionar para `_posts/2023-10-27-primeiros-socorros.md`.
