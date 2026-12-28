from .models import MinimalSource, MinimalSourceResults, StudentSearchResults
from .tokenizer import Tokenizer
from tqdm import tqdm
from pathlib import Path
from .index_storage import IndexStorage


class Retriever:

    def search_b_indexing(self, questions_list: list,
                          index_storage: IndexStorage,
                          file_path: str | Path, k: int) -> list:
        tokenizer = Tokenizer()
        bm, chunk_files = index_storage.load_data(file_path)
        all_data = []
        for q in tqdm(questions_list, desc="Building BM25 index",
                      unit="document"):
            tokenized_q = tokenizer.tokenize(q["question"])
            top = bm.get_top_n(tokenized_q, chunk_files, n=k)

            all_data.append({
                "question_id": q["question_id"],
                "question": q["question"],
                "question_tokens": tokenized_q,
                "results": top
            })

        return all_data

    def build_minimal_sources(self, data: list) -> list[MinimalSource]:
        sources = []
        for d in data:
            source = MinimalSource(
                file_path=d.path,
                first_character_index=d.first_index,
                last_character_index=d.last_index
            )
            sources.append(source)
        return sources

    def build_search_result(self, question_id: str, question: str,
                            retrieved_sources: list) -> MinimalSourceResults:
        return MinimalSourceResults(
            question_id=question_id,
            question=question,
            retrieved_sources=retrieved_sources
        )

    def build_student_results(self, data: list, k: int) -> None:
        student_result = []
        for q in tqdm(data, desc=" build_student_results", unit="model"):
            min_source = self.build_minimal_sources(q["results"])
            search_result = self.build_search_result(
                q["question_id"],
                q["question"],
                min_source
                )
            student_result.append(search_result)

        return StudentSearchResults(
            search_results=student_result,
            k=k)
