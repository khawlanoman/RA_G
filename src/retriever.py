from rank_bm25 import BM25Okapi


class Retriever:

    def search_b_indexing(self, questions_tokens, doc_tokens,chunk_files) -> None:
        bm = BM25Okapi(doc_tokens)
        tops = []
        # print("question_tokens:", questions_tokens)
        for q in questions_tokens:
            # print("question:",q)
            scores = bm.get_scores(q)
            top = bm.get_top_n(q,chunk_files,n=3)
            tops.append(top)
        # print(tops)
        return tops
