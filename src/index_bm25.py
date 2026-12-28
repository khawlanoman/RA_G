from rank_bm25 import BM25Okapi


class Indexbm25:
    """ this class for the bm25"""
    def load_bm25(self, doc_tokens: list) -> None:
        """ this method for inistalize the bm25"""
        bm = BM25Okapi(doc_tokens)
        return bm
