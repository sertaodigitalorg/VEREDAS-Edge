# Governança de contribuições do VEREDAS-Edge

O Edge adota o fluxo comunitário do workspace VEREDAS:

```text
branch de trabalho -> community -> integration -> main
```

| Destino | Origem permitida | Finalidade |
| --- | --- | --- |
| `community` | branch de trabalho ou fork | Receber e revisar contribuições vinculadas a issues do VEREDAS |
| `integration` | `community` do próprio repositório | Formar e validar uma candidata integrada |
| `main` | `integration` do próprio repositório | Publicar a revisão técnica oficial do Edge |

As três branches são permanentes. Seus rulesets bloqueiam exclusão, force push e
alteração sem Pull Request. `community` e `integration` exigem ao menos uma
aprovação. A promoção para `integration` exige uma aprovação dos Guardiões
Digitais do VEREDAS; `main` exige duas.

## Branches de trabalho

Use nomes curtos e descritivos, com um prefixo compatível com a mudança, por
exemplo: `feat/sincronizacao-segura`, `fix/retry-outbox`, `docs/operacao-offline`
ou `chore/atualizar-dependencias`.

Branches de trabalho não são ambientes nem referências de publicação. Depois do
merge, podem ser removidas; `community`, `integration` e `main` não podem.

## Issues e PRs

O backlog permanece centralizado no
[`sertaodigitalorg/VEREDAS`](https://github.com/sertaodigitalorg/VEREDAS/issues).
Um PR para `community` deve conter uma linha como:

```text
Issues: sertaodigitalorg/VEREDAS#12, sertaodigitalorg/VEREDAS#34
```

Para promover uma candidata, crie no VEREDAS uma issue cujo título comece por
`Publicação:`. Use a mesma issue nos PRs `community -> integration` e
`integration -> main`:

```text
Publicação: sertaodigitalorg/VEREDAS#56
```

O PR deve informar os testes executados, seus resultados e as limitações. A
promoção não autoriza merge, deploy ou migração destrutiva fora das aprovações já
definidas no projeto.
Na promoção para `main`, o workflow confirma que a issue `Publicação:` é a mesma
do PR `community -> integration` cujo merge commit corresponde ao SHA promovido.

## Automação e configuração

### Contrato versionado proposto para o piloto

O [ADR da candidata versionada](arquitetura/adr-governanca-candidata-versionada.md)
propõe registrar Issues e Publicação em `.github/governance/records/`. As linhas
na descrição continuam exigidas pelo check legado enquanto durar a transição.
Após o aceite do gate, elas passam a ser informativas. O registro de publicação
entra por um PR normal para `community`; seu caminho e conteúdo acompanham a
mesma candidata nas duas promoções. Em cada etapa, o revisor confere o diff
cumulativo associado à issue de publicação.

O workflow `governanca-promocoes.yml` valida a origem das promoções, a autoria por
membro ativo dos Guardiões e as referências às issues centrais. Antes da primeira
promoção, um administrador deve configurar no Edge o segredo de Actions
`VEREDAS_TEAM_READ_TOKEN` com permissão mínima de leitura da associação ao time.

Como os checks são associados ao commit, o workflow valida em conjunto todos os
PRs abertos que compartilham o mesmo SHA na versão que implementa a agregação.
O fechamento de um PR também agenda revalidação dos PRs restantes nessa versão.
A agregação reduz a reutilização indevida, mas a validade entre alterações e
revalidação permanece em homologação no TDG-02.

O workflow usa `pull_request_target`, mas nunca executa código da contribuição.
O checkout é fixado no `base.sha` da branch protegida e não persiste credenciais.
As execuções são serializadas por repositório e SHA.

Como o repositório é público, uma política de execução do GitHub Actions deve
autorizar `pull_request_target` exclusivamente para
`.github/workflows/governanca-promocoes.yml`. Não amplie a autorização para
outros workflows nem permita checkout ou execução do head do PR.

## Impacto nos demais repositórios

Mudanças no Edge entram no workspace principal somente por atualização revisada
do ponteiro do submódulo. Um PR do Edge não altera automaticamente o VEREDAS,
VEREDAS-Core ou VEREDAS-PWA. Se houver impacto em contratos de sincronização,
interfaces ou comportamento funcional, execute o Cross-Layer Impact Check e
sincronize os repositórios e fontes autorizadas aplicáveis.
