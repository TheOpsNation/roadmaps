# Platform Engineering (rascunho)

[← Roadmaps](../../README.md)

**Para quem:** quem já opera aplicações e quer construir caminhos prontos para outros times.  
**Antes de começar:** usar o terminal, ler código simples.

> A ordem segue só os pré-requisitos. **Não é um ranking de demanda**: a priorização por mercado depende do Radar #001.

## Etapas

| # | Etapa | Exercício |
| --- | --- | --- |
| 1 | Linux e shell | [log-triage](https://github.com/TheOpsNation/labs/tree/main/exercises/log-triage) |
| 2 | Git | [git-revert](https://github.com/TheOpsNation/labs/tree/main/exercises/git-revert) |
| 3 | Redes e HTTP | [healthcheck](https://github.com/TheOpsNation/labs/tree/main/exercises/healthcheck) |
| 4 | Automação com scripts | [healthcheck](https://github.com/TheOpsNation/labs/tree/main/exercises/healthcheck) |
| 5 | Containers | — |
| 6 | Integração e entrega contínua | — |
| 7 | Infraestrutura como código | — |
| 8 | Kubernetes | — |
| 9 | GitOps | — |
| 10 | Observabilidade | — |
| 11 | Segurança da entrega | — |
| 12 | Plataforma como produto | — |

Recursos e critérios de domínio de cada etapa estão em [track.json](track.json). Certificação não é exigência.

## Projetos práticos
Todos rodam localmente e de graça. Nenhum cria recurso pago.

### 1. Serviço com caminho até o artefato
Um serviço HTTP pequeno, com testes, imagem de container e pipeline.
Pronto quando: o pipeline falha com teste quebrado; a imagem não roda como root; o README leva do clone à execução.

### 2. Ambiente reproduzível por Git
O serviço em um cluster local, com o estado desejado versionado.
Pronto quando: apagar o cluster e recriá-lo não exige passo manual; uma mudança manual é detectada ou revertida.

### 3. Golden path mínimo
Um template que gera um serviço novo já com testes, pipeline e métricas.
Pronto quando: outra pessoa cria um serviço em menos de 30 min sem ajuda e anota onde travou.
