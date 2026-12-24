# Documentação de domínio

Como os skills de engenharia devem consumir a documentação de domínio deste repo ao explorar o código. Layout: **single-context**.

## Antes de explorar, leia

- **`GLOSSARY.md`** na raiz do repo.
- **`docs/adr/`**: leia os ADRs que tocam a área em que vai trabalhar.

Se algum desses arquivos não existir, **prossiga em silêncio**. Não avise da ausência nem sugira criá-los de antemão. O skill `/domain-modeling` (acionado por `/grill-with-docs` e `/improve-codebase-architecture`) cria esses arquivos quando termos ou decisões forem resolvidos.

## Estrutura

```
/
├── GLOSSARY.md
└── docs/adr/
    └── 0001-exemplo.md
```

## Use o vocabulário do glossário

Quando a saída citar um conceito de domínio (título de issue, proposta de refactor, hipótese, nome de teste), use o termo como definido em `GLOSSARY.md`, sem derivar para sinônimos que o glossário evita. Se o conceito não está no glossário, ou você está inventando linguagem (reconsidere) ou há uma lacuna real (anote para `/domain-modeling`).

## Sinalize conflitos com ADRs

Se a saída contradiz um ADR existente, diga isso explicitamente em vez de sobrescrever em silêncio:

> _Contradiz o ADR-0007, mas vale reabrir porque…_
