# semantic-search-market

Lab em Python para comparar busca lexical e semântica (ELSER) sobre um catálogo de mercado (`files/GroceryDataset.csv`) no Elasticsearch.

## Mapa dos arquivos

- `elasticsearch_connection.py`: `ElasticsearchConnection` (cliente sync/async), lê `config.yml`.
- `generate-data-load.py`: gera `files/output.json` a partir do CSV.
- `infra_lexical_index.py`: cria o índice lexical `grocery-catalog`.
- `ingestion_lexical_index.py`: indexa `files/output.json` em `grocery-catalog` (bulk async).
- `infra.py`, `ingestion.py`, `reindex.py`: índice semântico `grocery-catalog-elser`.
- `search.py`: compara busca semântica x lexical (índice `grocery-catalog-elser`).
- `search_lexical.py`: busca lexical simples (BM25) no índice `grocery-catalog`.

## Como rodar

```bash
source venv/bin/activate
pip install -r requirements-dev.txt
python infra_lexical_index.py
python ingestion_lexical_index.py
python search_lexical.py "seafood for grilling" --size 5
python -m pytest
```

Preencha `cloud_id` e `api_key` em `config.yml` antes de rodar.

## Cuidados

- Nunca commitar a `api_key` do `config.yml`.
- `venv/` e `.idea/` não são código do projeto.
- Testes em `tests/` (pytest, sem cluster, com cliente falso). Rode com `venv/bin/python -m pytest`.
- Comentários e respostas em português (pt-BR).

## Agent skills

### Issue tracker

Issues e specs como markdown local em `.scratch/<feature>/`; tudo em pt-BR. Ver `docs/agents/issue-tracker.md`.

### Triage labels

Vocabulário em português: `precisa-triagem`, `precisa-info`, `pronto-para-agente`, `pronto-para-humano`, `nao-sera-feito` (mapeados para os papéis canônicos). Ver `docs/agents/triage-labels.md`.

### Domain docs

Single-context (`GLOSSARY.md` e `docs/adr/` na raiz). Ver `docs/agents/domain.md`.
