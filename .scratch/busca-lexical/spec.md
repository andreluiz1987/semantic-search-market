## Declaração do problema

Quem estuda o catálogo de mercado precisa de uma forma simples de fazer uma busca puramente lexical (BM25) sobre os produtos, sem depender de embeddings, para ter uma base de comparação com a busca semântica. Hoje a única busca lexical está misturada com a comparação semântica x lexical e aponta para o índice semântico. Além disso, o repo não tem documentação para agentes nem testes.

## Solução

Uma busca lexical independente, executada por linha de comando: o usuário informa um termo, opcionalmente a quantidade de resultados, e vê uma tabela com score, nome e descrição dos produtos mais relevantes do índice lexical. O repo passa a ter um `AGENTS.md` enxuto, em português, que orienta agentes e pessoas sobre estrutura, execução e cuidados.

## Histórias de usuário

1. Como estudante de busca, quero buscar um termo no catálogo pela linha de comando, para ver rapidamente os produtos mais relevantes.
2. Como estudante de busca, quero limitar a quantidade de resultados, para focar nos primeiros colocados.
3. Como estudante de busca, quero que o padrão seja 5 resultados, para não precisar informar sempre.
4. Como estudante de busca, quero ver o score de cada resultado, para entender o ranking BM25.
5. Como estudante de busca, quero que o nome pese mais que a descrição, para que produtos cujo nome casa com o termo apareçam primeiro.
6. Como estudante de busca, quero descrições truncadas na saída, para que a tabela seja legível.
7. Como estudante de busca, quero uma mensagem clara quando não há resultados, para não confundir com erro.
8. Como estudante de busca, quero que a busca use o índice lexical dedicado, para comparar sem influência de embeddings.
9. Como estudante de busca, quero que a busca não altere o script de comparação existente, para não quebrar meus experimentos.
10. Como pessoa que mantém o repo, quero que a conexão com o Elasticsearch seja reaproveitada, para não duplicar configuração.
11. Como pessoa que mantém o repo, quero que a lógica de busca seja testável sem cluster, para validar a query sem credenciais.
12. Como agente de código, quero um `AGENTS.md` com o mapa dos arquivos, para me orientar rápido no repo.
13. Como agente de código, quero saber a ordem de execução dos scripts, para rodar o fluxo corretamente.
14. Como agente de código, quero saber que a `api_key` nunca deve ser commitada, para não vazar segredos.
15. Como agente de código, quero saber que `venv/` e `.idea/` não são código do projeto, para não editá-los.
16. Como pessoa que mantém o repo, quero documentação em português, para casar com a língua de trabalho.
17. Como pessoa que mantém o repo, quero instruções de como rodar os testes no `AGENTS.md`, para qualquer um validar mudanças.

## Decisões de implementação

- A busca lexical é um módulo novo e independente; o script de comparação semântico x lexical existente não é alterado.
- Índice consultado: o índice lexical (`grocery-catalog`), não o índice semântico.
- Tipo de consulta: `multi_match` sobre nome (peso 2) e descrição (peso 1), BM25 puro, sem fuzziness, sinônimos ou filtros.
- Interface: termo como argumento posicional e opção de tamanho (padrão 5). Saída em tabela de texto simples, sem `pandas` e sem dependências novas.
- A função de busca recebe o cliente do Elasticsearch, o termo e o tamanho, e devolve uma lista de resultados com score, nome e descrição. A conexão é criada só na entrada do programa, reaproveitando a conexão existente.
- O `AGENTS.md` fica na raiz, é enxuto (uma a duas telas) e está em pt-BR.
- Estado atual: o `AGENTS.md` e a busca lexical já foram implementados; falta a cobertura de testes.

## Decisões de teste

- Um bom teste verifica comportamento externo, não detalhes de implementação.
- Seam único: a função de busca, chamada com um cliente falso que devolve uma resposta no formato de hits do Elasticsearch.
- Verificar: a consulta enviada (índice, `multi_match`, pesos, tamanho), o mapeamento do resultado (score, nome, descrição) e o caso sem hits (lista vazia).
- Não testar a interface de linha de comando (só leitura de argumentos e impressão) nem o `AGENTS.md`.
- Prior art: não há testes no repo. `pytest` entra como única dependência nova, apenas de desenvolvimento.

## Fora de escopo

- Fuzziness, sinônimos, filtros por categoria, marca ou preço, paginação.
- Mudanças na busca semântica ou na ingestão.
- Testes de integração automatizados contra o cluster.

## Notas adicionais

- Smoke test manual contra o cluster real depende da `api_key` do usuário e fica como checklist, não como trabalho de agente.
