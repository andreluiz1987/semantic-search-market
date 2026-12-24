import argparse

from elasticsearch_connection import ElasticsearchConnection

INDEX = "grocery-catalog"


def truncate(text, max_words=20):
    words = text.split()
    if len(words) <= max_words:
        return text
    return ' '.join(words[:max_words]) + '...'


def search_lexical(client, term, size=5):
    response = client.search(
        index=INDEX,
        size=size,
        query={
            "multi_match": {
                "query": term,
                "fields": ["name^2", "description"],
            }
        },
    )
    return [
        {
            "score": hit["_score"],
            "name": hit["_source"].get("name", ""),
            "description": hit["_source"].get("description", ""),
        }
        for hit in response["hits"]["hits"]
    ]


def main():
    parser = argparse.ArgumentParser(description="Busca lexical (BM25) no catálogo")
    parser.add_argument("term", help="termo de busca")
    parser.add_argument("--size", type=int, default=5, help="quantidade de resultados (padrão 5)")
    args = parser.parse_args()

    client = ElasticsearchConnection().get_client()
    results = search_lexical(client, args.term, args.size)

    if not results:
        print("Nenhum resultado.")
        return

    print(f"{'Score':<8} {'Nome':<40} Descrição")
    for r in results:
        print(f"{r['score']:<8.3f} {truncate(r['name'], 8):<40} {truncate(r['description'])}")


if __name__ == '__main__':
    main()
