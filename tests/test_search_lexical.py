from search_lexical import search_lexical


class FakeClient:
    """Cliente falso do Elasticsearch: registra a chamada e devolve hits fixos."""

    def __init__(self, hits=()):
        self.calls = []
        self._hits = list(hits)

    def search(self, **kwargs):
        self.calls.append(kwargs)
        return {"hits": {"hits": self._hits}}


def test_envia_multi_match_no_indice_lexical_com_peso_no_nome():
    client = FakeClient()

    search_lexical(client, "seafood for grilling", size=3)

    assert client.calls == [
        {
            "index": "grocery-catalog",
            "size": 3,
            "query": {
                "multi_match": {
                    "query": "seafood for grilling",
                    "fields": ["name^2", "description"],
                }
            },
        }
    ]


def test_mapeia_score_nome_e_descricao_de_cada_hit():
    client = FakeClient(
        hits=[
            {"_score": 7.5, "_source": {"name": "Camarão", "description": "Camarão para grelhar"}},
            {"_score": 3.25, "_source": {"name": "Salmão", "description": "Filé de salmão"}},
        ]
    )

    resultados = search_lexical(client, "seafood")

    assert resultados == [
        {"score": 7.5, "name": "Camarão", "description": "Camarão para grelhar"},
        {"score": 3.25, "name": "Salmão", "description": "Filé de salmão"},
    ]


def test_sem_hits_devolve_lista_vazia():
    assert search_lexical(FakeClient(hits=[]), "nada") == []


def test_tamanho_padrao_e_cinco():
    client = FakeClient()

    search_lexical(client, "arroz")

    assert client.calls[0]["size"] == 5
