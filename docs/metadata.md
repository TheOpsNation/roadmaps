# Metadados de conteúdo (rascunho v0)

Formato pensado para o SaaS ler sem interpretar Markdown: cada coleção tem um JSON; o texto longo fica em `.md` apontado por `path`.

## Campos comuns
| Campo | Regra |
| --- | --- |
| `id` | slug kebab-case, único, estável, nunca reutilizado |
| `title` | texto |
| `area` | `linux`, `redes`, `git`, `programacao`, `cloud`, `iac`, `containers`, `ci-cd`, `gitops`, `observabilidade`, `seguranca`, `finops`, `ia`, `plataforma` |
| `level` | `iniciante`, `intermediario`, `avancado` |
| `status` | `rascunho`, `revisado`, `publicado` |
| `skills` | ids de `roadmaps/skills.yaml`. Fica vazio até o arquivo existir |

Escopo: `id` é único dentro da sua coleção. Id de etapa vale dentro da trilha e o SaaS o referencia como `<trilha>/<etapa>` (assim não colide com ids de competência).

## Por coleção
- **Recurso** (`resources/resources.json`): `url`, `language`, `type` (`doc`, `livro`, `especificacao`), `cost` (`gratis`), `verified_at`. Recurso não tem `status` nem `skills`: dos campos comuns, usa só `id`, `title`, `area` e `level`.
- **Trilha** (`tracks/<slug>/track.json`): `audience`, `prerequisites`, `steps[]` com `requires`, `resources`, `exercises`, `mastery`, `demand`.
- **Exercício** (`labs/exercises/<id>/exercise.json`): `minutes`, `requires`, `check`.

## Taxonomia de competências
`skills.yaml` é do Market Radar. `area` serve só para navegação e não é uma taxonomia de competências: não mede, não classifica vaga e não entra em ranking.

`demand` fica `null` até o Radar #001. Depois recebe `{"n": ..., "N": ..., "radar": "001"}`.
