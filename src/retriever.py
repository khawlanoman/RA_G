from rank_bm25 import BM25Okapi

import numpy as np
class Retriever:

    def search_b_indexing(self, questions_tokens, doc_tokens,chunk_files) -> None:
        bm = BM25Okapi(doc_tokens)
        tops = []
        # print("question_tokens:", questions_tokens)
        for q in questions_tokens:
            print("question:",q)
            scores = bm.get_scores(q)
            top_indices = np.argsort(scores)[::-1][:8]

            # for index in top_indices:
            #     print("File:", chunk_files[index].path)
            #     print("Score:", scores[index])
            #     print("Text:", chunk_files[index].text[:200])
            #     print("--------------------")

            top = bm.get_top_n(q,chunk_files,n=1)
            print(top)
            tops.append(top)
        # print(tops)
        return tops
