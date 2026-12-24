# 01: Testes da busca lexical com cliente falso

**Status:** implementado (falta só o smoke test manual do usuário)

**Bloqueado por:** nenhum (pode começar imediatamente)

**Spec:** `.scratch/busca-lexical/spec.md`

## O que construir

Testes automatizados da busca lexical, sem precisar de cluster nem de credenciais, usando `pytest` como dependência de desenvolvimento. Os testes passam pela função de busca com um cliente falso e verificam a consulta enviada (índice lexical, `multi_match`, nome com peso 2 e descrição, tamanho repassado), o mapeamento dos resultados (score, nome, descrição) e o caso sem resultados. O `AGENTS.md` deixa de dizer que não há testes e explica como rodar a suíte.

## Critérios de aceitação

- [x] `pytest` aparece como dependência de desenvolvimento e a suíte roda localmente com um comando documentado.
- [x] Teste verifica a consulta enviada ao cliente: índice, tipo de consulta, campos com pesos e tamanho.
- [x] Teste verifica o mapeamento de score, nome e descrição a partir de uma resposta de hits falsa.
- [x] Teste verifica que zero hits resulta em lista vazia.
- [x] `AGENTS.md` documenta como rodar os testes e não afirma mais que não há testes.
- [ ] Checklist manual (usuário, com a `api_key` preenchida): rodar a busca com o termo "seafood for grilling" no índice lexical e conferir que volta uma tabela coerente.

