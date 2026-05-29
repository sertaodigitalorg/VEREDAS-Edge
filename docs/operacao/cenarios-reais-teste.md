# Cenarios Reais de Teste do Edge

## Objetivo

Descrever a execucao embarcada dos principais modulos, detalhando o que precisa estar disponivel localmente, como cada persona interage com o Edge e quais eventos devem voltar ao Core.

## Personas cobertas no Edge

- motorista;
- monitor;
- gestor local ou operador do edge-admin;
- aluno;
- responsavel no momento da entrega;
- paciente;
- tecnico de campo;
- agente de resposta em campo.

## Regras operacionais comuns

1. Toda acao critica deve funcionar offline.
2. O `local-api` deve persistir a operacao em SQLite antes de tentar sincronizar.
3. Os eventos devem entrar em `sync_outbox` na ordem em que a viagem acontece.
4. O Edge so depende do Core para a carga inicial e a reconciliacao posterior.

## Modulo Educacao

### Cenario real 1: importacao da rota escolar e execucao completa da ida e volta

#### Contexto

O Core ja aprovou o aluno, tirou a demanda da fila de espera e publicou a rota do dia para o veiculo escolar. O Edge precisa importar a lista, operar a ida, registrar a volta e confirmar a entrega do aluno em casa.

#### Pre-condicoes

- o Edge do veiculo esta ativo e vinculado a rota correta;
- o `local-api` recebeu ou esta pronto para receber a carga do dia;
- as PWAs de motorista e monitor estao acessiveis no dispositivo;
- existe conectividade inicial ou uma carga local previamente armazenada.

#### Passo a passo no Edge

1. O operador do `edge-admin` inicia a sincronizacao da jornada do dia.
2. O `local-api` importa do Core a rota, os alunos esperados, os pontos, as janelas e as observacoes operacionais.
3. O Edge grava a carga local e exibe a confirmacao de que a viagem esta pronta para uso offline.
4. O motorista abre a interface do condutor, realiza o checklist do veiculo e inicia a viagem.
5. O monitor abre a lista nominal de passageiros e valida o primeiro ponto de coleta.
6. No embarque de cada aluno, o monitor registra `embarcou`, `ausente` ou `nao liberado pelo responsavel`.
7. Cada acao gera um evento local com `eventId`, horario real e contexto da rota.
8. Ao chegar na escola, o motorista encerra o trecho da ida e o monitor confirma a entrega dos alunos.
9. No retorno, a lista da tarde e reaberta no Edge com os alunos autorizados a voltar para casa.
10. O monitor confirma o reembarque apos a saida da escola.
11. Em cada parada final, o monitor registra se o aluno foi entregue ao responsavel, liberado sozinho ou se houve excecao.
12. O motorista encerra a rota quando o ultimo aluno chega ao destino e o Edge consolida os eventos pendentes na `sync_outbox`.
13. Quando a conectividade retorna, o `local-api` envia embarques, ausencias, ocorrencias, chegada na escola e entrega em casa ao Core.

#### Cena por persona

- Aluno: entra no veiculo na ida, chega na escola, reembarca ao fim do turno e e entregue no ponto final definido.
- Responsavel: aparece como referencia da entrega ou da nao liberacao do aluno, mesmo sem operar interface propria no Edge.
- Motorista: executa somente checklist, inicio de rota, navegacao assistida, saida e encerramento.
- Monitor: confirma presenca, ausencia, intercorrencia e entrega final.
- Gestor local: verifica se a carga chegou corretamente, se ha eventos presos na fila local e se a sincronizacao foi concluida.

#### Evidencias esperadas no Edge

- manifesto local de ida e volta disponivel offline;
- eventos persistidos em SQLite antes do envio;
- `sync_outbox` com registros de presenca, ausencia e entrega;
- indicador claro de quais eventos ja foram reconciliados com o Core.

### Cenario real 2: aluno ausente na ida e retorno sem ocorrencia

1. O monitor marca o aluno como ausente no ponto da manha.
2. O Edge retira o aluno da sequencia operacional restante da ida.
3. O evento fica pendente em `sync_outbox` ate haver conectividade.
4. O aluno nao aparece na lista de entrega na escola.
5. Se o aluno tambem nao estiver previsto no retorno, a rota segue sem reincorporacao manual.

## Modulo Saude

### Cenario real 1: coleta domiciliar, atendimento e retorno do paciente

#### Passo a passo no Edge

1. O `edge-admin` importa a viagem sanitaria do dia com pacientes, acompanhantes e unidades de destino.
2. O motorista inicia a viagem e segue a ordem de coletas aprovada no Core.
3. O monitor registra embarque do paciente e do acompanhante, observando restricoes visiveis no manifesto local.
4. A chegada na unidade assistencial gera evento local imediato.
5. Se o atendimento atrasar, o monitor registra `aguardando liberacao medica` para justificar tempo parado.
6. No retorno, o paciente e reembarcado e a entrega em domicilio e registrada.
7. Todos os fatos entram em `sync_outbox` e retornam ao Core quando houver conectividade.

#### Cena por persona

- Paciente: vive a jornada de coleta, atendimento e retorno com rastreabilidade completa.
- Motorista: opera uma sequencia de coletas e destinos assistenciais.
- Monitor: registra embarque, espera e entrega.
- Gestor local: acompanha atrasos, no-show e pendencias de sincronizacao.

## Modulo Administracao

### Cenario real 1: viagem institucional com passageiros autorizados

1. O Edge importa a ordem de viagem administrativa.
2. O motorista confirma saida da garagem, coleta de passageiros e chegada ao destino.
3. O retorno e encerrado no dispositivo com quilometragem e observacao operacional.
4. Os eventos sao enviados ao Core para auditoria de uso da frota.

#### Cena por persona

- Solicitante institucional: sabe que a viagem saiu, chegou ao destino e retornou com trilha operacional.
- Motorista: confirma marcos da viagem e registra observacoes finais.
- Gestor local: acompanha eventuais desvios e sincronizacao pendente.

## Modulo Assistencia Social

### Cenario real 1: deslocamento territorial com atendimento CRAS ou CREAS

1. O roteiro do dia e carregado no Edge com beneficiarios e tecnicos vinculados.
2. O motorista executa os deslocamentos e o monitor registra embarque, atendimento realizado e retorno.
3. Ocorrencias de ausencia, recusa ou mudanca de endereco ficam registradas localmente.
4. O Core recebe a trilha completa quando a sincronizacao ocorrer.

#### Cena por persona

- Beneficiario: tem seu deslocamento e atendimento marcados com horario real.
- Motorista: executa o percurso territorial previsto.
- Monitor ou tecnico social: registra comparecimento, ausencia e retorno.
- Gestor local: verifica pendencias e ocorrencias sociais antes da reconciliacao.

## Modulo Defesa Civil

### Cenario real 1: retirada emergencial de familias para abrigo temporario

1. O Edge recebe uma ordem emergencial com prioridade maxima.
2. O motorista inicia a operacao sem depender de nova consulta ao Core durante a execucao.
3. O monitor registra pessoas embarcadas por ponto critico e destino de abrigo.
4. Se a conectividade cair, a operacao continua offline ate o fim do ciclo.
5. Ao voltar a rede, o Edge envia todos os eventos acumulados para consolidacao central.

#### Cena por persona

- Agente de resposta em campo: registra retirada, lotacao e entrega no abrigo.
- Motorista: executa a remocao com prioridade e baixa dependencia de rede.
- Gestor local: monitora se a ordem emergencial foi carregada e se os eventos estao preservados.

## Modulo Obras

### Cenario real 1: deslocamento de equipe e ativo pesado para frente de servico

1. O Edge importa a ordem de servico, o endereco da obra e o checklist da maquina ou veiculo.
2. O motorista executa saida, chegada, inicio da frente de trabalho e retorno.
3. O tecnico de campo registra marcos de execucao e eventual interrupcao.
4. O Edge mantem a evidencia local ate confirmar a reconciliacao no Core.

#### Cena por persona

- Tecnico de campo: marca inicio, pausa, retomada e conclusao da atividade.
- Motorista: confirma deslocamento do ativo pesado e retorno ao patio.
- Gestor local: acompanha se a ordem foi executada e sincronizada sem perda de evidencias.

## Criterios de aceite comuns no Edge

- as PWAs operam com a carga local previamente sincronizada;
- nenhuma confirmacao critica depende de internet no momento da acao;
- cada evento local entra em `sync_outbox` uma unica vez e pode ser reenviado com idempotencia;
- motorista e monitor conseguem distinguir claramente viagem ativa, pendencia local e sincronizacao concluida;
- o Edge preserva a ordem logica entre inicio de viagem, embarque, parada, entrega e encerramento.