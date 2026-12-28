from rank_bm25 import BM25Okapi


class Indexbm25:

    def load_bm25(self, doc_tokens: list) -> None:
        bm = BM25Okapi(doc_tokens)
        return bm
