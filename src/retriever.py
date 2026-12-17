from rank_bm25 import BM25Okapi

import numpy as np
class Retriever:

    def search_b_indexing(self, questions_tokens, doc_tokens,chunk_files) -> None:
        bm = BM25Okapi(doc_tokens)
       
        all_data = []
        for q in questions_tokens:

            scores = bm.get_scores(q)

            top = bm.get_top_n(q,chunk_files,n=5)
          
            all_data.append({
               "question:" :q,
               "result:": top
            })
        return all_data
