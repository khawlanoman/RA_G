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
        #    
            # top_indices = sorted(
            #     range(len(scores)),
            #     key=lambda idx: scores[idx],
            #     reverse=True
            # )[:8]

            # for rank, idx in enumerate(top_indices[:5], start=1):
            #     chunk = chunk_files[idx]

            #     print(f"\n--- RANK {rank} ---")
            #     print("File:", chunk.path)
            #     print("Start:", chunk.first_index)
            #     print("End:", chunk.last_index)
            # # 
            top = bm.get_top_n(q,chunk_files,n=8)
            # print(top)
            tops.append(top)
        # print(tops)
        return tops
