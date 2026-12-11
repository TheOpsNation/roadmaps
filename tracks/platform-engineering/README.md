# Platform Engineering (rascunho)

> Ordem só por pré-requisito. **Não é um ranking de demanda**: a priorização por mercado depende do Radar #001.

Etapas, recursos e critérios de domínio ficam em [`track.json`](track.json).

Linux e shell → Git → Redes e HTTP → Automação → Containers → CI/CD → IaC → Kubernetes → GitOps → Observabilidade → Segurança → Plataforma como produto

Certificação não é exigência.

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
