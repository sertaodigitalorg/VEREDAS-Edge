# ADR — Registros versionados e evidência de governança no Edge

Status: proposta de piloto, TDG-02 **PARTIAL**. Decisão vinculada à [issue #45](https://github.com/sertaodigitalorg/VEREDAS/issues/45).

## Contexto e decisão

O texto do PR pode mudar sem alterar seu commit. O piloto coloca as referências
normativas de Issues e Publicação na árvore Git. O corpo do PR permanece como
espelho informativo e continua sendo preenchido durante a transição. O modelo
local usa um [esquema JSON](../../.github/governance/manifest.schema.json) e uma
[implementação de referência](../../.github/scripts/governanca_manifesto.py).
Este PR propõe o contrato e sua verificação local. A ativação depende da
homologação da integração e de decisão posterior sobre as proteções do GitHub.

## Composição e promoções

Os registros em `.github/governance/records/<nome-unico>.json` são aditivos.
O PR de contribuição adiciona exatamente um registro `contribution` com as
issues centrais. O PR que fecha a composição da candidata pode adicionar
também um registro `publication`, associado a uma issue real do VEREDAS cujo
título começa por `Publicação:`. O esquema define formato e tipos. O adaptador
deve rejeitar JSON duplicado, blobs superiores a 4 KiB, symlinks e registros
alterados, movidos ou removidos no diff, inclusive renames apresentados como
deleção e adição. O validador vem da revisão protegida. Arquivos da candidata
são lidos como dados, por identidade do repositório, árvore e blob.

1. Abrir a issue de publicação e identificar o lote cumulativo. Integrar o
   registro por um PR de trabalho para `community`, com sua própria issue de
   trabalho. Registrar na issue de publicação a ponta aprovada e o inventário
   cumulativo. O manifesto não contém o SHA do próprio commit.
2. Promover `community -> integration` pelo fluxo existente. O diff fixado pode
   trazer vários registros de contribuição e deve trazer exatamente uma
   publicação nova ativa em relação ao destino. O gate recebe, de fonte
   autenticada independente do PR, o aceite do lote contendo PR, base, head,
   revisão verificada, árvore de merge proposta e caminho e digest do registro
   de publicação. Sem coincidência integral, o lote fica bloqueado. A
   aprovação dos Guardiões cobre toda a candidata, inclusive alterações
   antigas que vierem no intervalo.
3. Promover `integration -> main` com o mesmo registro e a mesma issue.
   Resolver por API a promoção única de `community -> integration` cujo merge
   commit é o head da promoção atual. Conferir caminho e hash dos bytes do
   registro selecionado naquela promoção, sua topologia e a evidência
   preservada da árvore resultante.

O adaptador compara ancestrais, mudanças cumulativas e a árvore de merge
candidata nos SHAs fixados. A seleção de registros segue o delta resultante
contra a árvore do destino, incluindo exclusões. Conflito, mais de uma
publicação nova ativa, mudanças fora do escopo aceito ou divergência entre árvores
exigem pausa e revisão. O piloto processa um lote de publicação por vez até
`main`. Se outra publicação já avançou para `integration`, o modelo bloqueia
a promoção conjunta para revisão do contrato, mantendo as branches protegidas.
Mudanças de ponta exigem recomposição, nova evidência e nova revisão conforme
as regras vigentes. Adicionar um registro de publicação não seleciona um
subconjunto arbitrário dos commits das branches.

Uma publicação abandonada antes de chegar a `integration` pode ser cancelada
por registro aditivo `publication-cancellation` em outro PR para `community`.
O campo `cancels` identifica o nome do arquivo da publicação original. O
adaptador verifica na origem protegida que o registro original existe, ainda
está pendente e não tem cancelamento anterior. O autor do cancelamento deve
ser Guardião ativo e o PR deve incluir seu registro de contribuição. O lote
cumulativo leva o registro original e seu cancelamento como histórico e
seleciona somente a publicação ativa. O cancelamento não altera os arquivos
funcionais do lote. Um incidente após a entrada em `integration` exige a
recuperação revisada da candidata e uma nova decisão de publicação.

O parser adota semântica de inteiro do JSON Schema: números integrais como
`45.0` são normalizados sem arredondamento. Também rejeita chaves repetidas e
aplica limites de tamanho antes da validação estrutural.

## Evidência e chaves

O payload canônico inclui domínio e versão do formato, repositório, número do
PR, repositório e branch de origem, destino, base e head, digest do conjunto
ordenado de registros, versão da política, revisão da observação, decisão,
horário e `key_id`. O adaptador calcula a revisão sobre observação autenticada
do GitHub e representa no mínimo a árvore de merge, a identidade do PR e
o estado dos dados externos usados na decisão, inclusive associação ao time
e identidade e tipo das issues. Título e corpo do PR ficam fora da decisão.
O consumidor obtém a revisão corrente por fonte independente da evidência.
O aceite autenticado do lote é uma entrada independente da evidência de
execução. O contrato de sua autoria, armazenamento e revogação faz parte do
adaptador a homologar. Uma avaliação com outra revisão, SHA, PR ou destino é recusada mesmo se a
assinatura for válida.

Produção futura: assinatura assimétrica em serviço gerenciado com chave
privada não exportável. Validar o algoritmo escolhido com o provedor; o teste
local usa Ed25519 com chave descartável. Separar identidade do publicador de
Checks da autoridade de assinatura. Usar acesso de curta duração com escopo de
repositório e função, por exemplo OIDC quando disponível, identidade restrita
ao workflow confiável e revisão do código que chama o assinador. Manter
algoritmo, chaves públicas, janelas de validade e revogação em configuração
revisada fora da candidata. Aceitar a chave anterior apenas na janela formal
de transição; revogar imediatamente em incidente e revalidar candidatas em
curso. Registrar eventos de assinatura, rotação e revogação. Chave desconhecida
ou revogada, API indisponível e evidência ausente, ambígua, vencida ou sem
assinatura verificável bloqueiam a decisão. O piloto não provisiona chaves.

## Integração proposta e tratamento de concorrência

O adaptador, a construir em sandbox, deve paginar as consultas, obter a árvore
de merge exata, fixar a revisão dos dados autorizativos e gerar uma única
decisão para os contextos aplicáveis. Uma avaliação mais antiga não pode
sobrescrever uma revisão mais nova no armazenamento do gate. Revalidar PRs
abertos nas mudanças de head/base, reaberturas, alterações relevantes de
estado e mudanças externas pertinentes. Revisão sem PR elegível não gera
sucesso. Correlacionar ID do check, app, PR, branch, head, base, árvore e
revisão dos dados. Reprocessar estados incompletos com deduplicação e exigir
avaliação da candidata vigente. Limitar concorrência ajuda a reduzir carga.
A garantia depende do consumo da avaliação atual no momento da autorização.

Em sandbox, avaliar um check distinto emitido por um GitHub App identificado
ou um gate da fila de merge que valide a candidata exata. Dado que status
checks do GitHub são associados a commits, testar se a regra efetiva exige o
candidato correto e rejeita evidências fora da revisão autorizada. Uma
assinatura válida associada a um status assíncrono ainda deixa uma janela
entre a última leitura e a autorização. Se o mecanismo nativo não incorporar
a revisão dos dados mutáveis no ponto da decisão, manter o TDG-02 PARTIAL e
submeter outra integração a decisão específica. Preservar os requisitos
nativos de revisão e as Policies existentes. O workflow privilegiado deve
usar apenas código revisado e dados do PR, com credenciais mínimas e Actions
fixadas por SHA.

Referências: [checks obrigatórios](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks),
[pull_request_target](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target)
e [OIDC do GitHub Actions](https://docs.github.com/en/actions/concepts/security/openid-connect).

## Migração, testes e recuperação

1. Revisar esta proposta com o workflow e o contrato legado vigentes. Concluir
   testes do esquema, política e assinatura.
2. Mediante autorização própria, construir o adaptador e homologá-lo em sandbox.
   Em auditoria paralela, comparar a avaliação antiga com a nova. Cobrir
   concorrência, paginação, alteração de base/head, eventos atrasados,
   fechamento/reabertura e revogação. Exercitar a continuidade das duas
   promoções sobre uma árvore cumulativa. Evidências locais comprovam a decisão
   de referência; o aceite de GitHub exige observação da regra efetiva.
3. Preparar e distribuir os arquivos inertes nas três bases pelo fluxo regular.
   Registrar quais PRs legados precisam fechar sob o contrato antigo e quais
   devem adicionar registro antes do corte. Auditar que a definição ativa em
   `main` encontra o validador esperado nas três bases.
4. Após um gate específico, vincular a proteção à identidade do produtor e
   ativar o contrato obrigatório. Evitar fallback silencioso ao corpo do PR.
   Em regressão, congelar a promoção e recuperar por PR de reversão revisado
   do par workflow/validador, com trilha de decisão e sem reescrever histórico.

Testes locais: positivos e negativos do parser e das regras de promoção,
integração da assinatura com chaves Ed25519 efêmeras e regressão do validador
legado. Executar com `python -I -B -m unittest discover -s .github/tests -v`.
O teste criptográfico requer OpenSSL no PATH ou `VEREDAS_TEST_OPENSSL`
apontando para o executável. Suite de integração real do GitHub permanece
pendente. O impacto está limitado à governança técnica do Edge.
