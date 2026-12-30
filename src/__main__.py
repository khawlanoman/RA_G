
from .loader import Loader
from .chunker import Chunker
from .tokenizer import Tokenizer
from .load_questions import Load_question
from .retriever import Retriever
from .index_bm25 import Indexbm25
from .index_storage import Indexstorage
from .answer_generate import Answer_generate
from .models import MinimalAnswer, StudentSearchResultsAndAnswer
from .create_output_files import create_search_results
import fire
from pathlib import Path
from tqdm import tqdm
import time


def index(max_chunk_size: int) -> str:
    """this function for indexing part is split
        the context of source files  to chunks and save it to a pkl file """
    loader = Loader()
    if (max_chunk_size is None or isinstance(max_chunk_size, bool) or not isinstance(max_chunk_size, int)
        or max_chunk_size <= 0):
        return "Error: max_chunk_size must be a positive integer."
    if max_chunk_size < 200:
        return "Error: max_chunk_size must be greater than 200."
    folder_vllm = "./data/raw/vllm-0.10.1"
    pkl_file = "./data/processed/bm25_storeindex.pkl"
    files = loader.loader_path(folder_vllm)
    chunker = Chunker()
    tokenizer = Tokenizer()
    source_files = loader.create_sources_files(files)
    chunk_files = chunker.create_splitters_sources(source_files, max_chunk_size)
    list_tokens = []

    for i in tqdm(chunk_files, desc="Tokenizing", unit="chunk"):
        list_tokens.append(tokenizer.tokenize(i.text))

    score_t = indexbm25.load_bm25(list_tokens)
    data = [score_t, chunk_files]
    indexstor.save_data(data, pkl_file)

    return ("Ingestion complete! Indices saved under"
            "data/processed/bm25_storeindex.pkl")


def search(query: str, k: int) -> str:
    """ this function for seach the best chunks
        for one questions by the number chunks we want (k)"""
    if (k is None or isinstance(k, bool) or not isinstance(k, int) or k <= 0):
        return "Error: k must be a positive integer."
    if(query is None or isinstance(query,bool) or not isinstance(query, str)):
        return ("Error: query must be a string ")
    if not query.strip():
        return ("Error: Question cannot be empty")
    pkl_file = "./data/processed/bm25_storeindex.pkl"

    list_query = [{'rag_questions': [{"question_id": "q1",
                                      "question": query}]}]
    question_list = tokenizer.questions_list(list_query)
    load = retriever.search_b_indexing(question_list, indexstor, pkl_file, k)

    student_results = retriever.build_student_results(load, k)
    result = student_results.search_results
    all_search = ""

    for i in result:
        re = i.retrieved_sources
        for a in re:
            all_search += (f"{a.file_path} [{a.first_character_index}"
                           f":{a.last_character_index}]\n")

    return all_search


def search_dataset(dataset_path: str, k: int, save_directory: str) -> str:
    """this function for search the best chunks
    to the questions and save the reesult in a json file """
    if (dataset_path is None or isinstance(dataset_path, bool)
        or not isinstance(dataset_path, (str, Path))):
        return "Error: dataset_path must be a valid file path."
    if (save_directory is None):
        return "Error: save_directory must be a valid directory path."
    # if not save_directory.is_dir():
    #     return "Error: save_directory must point to an existing directory."
    input_path = Path(dataset_path)

    if not input_path.is_file():
        return "Error: dataset_path must point to an existing file."
    if not isinstance(k, int) or k <= 0:
        return ("Error: k must be a  number and positive")

    pkl_file = "./data/processed/bm25_storeindex.pkl"
    read_question = load_question.read_files(dataset_path)
    # if not isinstance(read_question, str):
    #     print(read_question)
    #     return

    question_list = tokenizer.questions_list(read_question)
    load = retriever.search_b_indexing(question_list, indexstor, pkl_file, k)

    student_results = retriever.build_student_results(load, k)
    create_search_results(student_results, save_directory, input_path.name)
    return ("Saved student_search_results to"
            f"{save_directory}/{input_path.name}")


def answer(query: str, k: int) -> str:
    """this function for generate a answer for one question"""
    if (k is None or isinstance(k, bool) or not isinstance(k, int) or k <= 0):
        return "Error: k must be a positive integer."
    if(query is None or isinstance(query,bool) or not isinstance(query, str)):
        return ("Error: query must be a string ")
    if not query.strip():
        return ("Error: Question cannot be empty")
    pkl_file = "./data/processed/bm25_storeindex.pkl"
    list_query = [{'rag_questions': [{"question_id": "q1",
                                      "question": query}]}]
    question_list = tokenizer.questions_for_answer(list_query)

    load = retriever.search_b_indexing(question_list, indexstor, pkl_file, k)
    # print(load)
    for d in load:
        chunk_text = []
        quest = ""
        for k, v in d.items():

            if k == "question":
                quest = v
            if k == "results":
                for i in v:
                    chunk_text.append(i.text)
        # print(chunk_text)
        create_prompt = answer_generate.create_prompt(quest, chunk_text)
        generate_answer = answer_generate.generate_answer(create_prompt)
        clean_answer = generate_answer.strip()
    return clean_answer


def answer_dataset(student_search_results_path: str,
                   save_directory: str) -> str:
    """ this function for generate the answers for a
    group of questions  and save the data in  a json file"""

    if (student_search_results_path is None or isinstance(student_search_results_path, bool)
        or not isinstance(student_search_results_path, (str, Path))):
        return "Error: student_search_results_path must be a valid file path."
    if (save_directory is None):
        return "Error: save_directory must be a valid directory path."
    load_question = Load_question()
    answer_generate = Answer_generate()
    student_path = Path(student_search_results_path)
    if not student_path.is_file():
        return ("Error: student_search_results_path must be a file")

    read_student_search = load_question.read_seach_file(student_path)

    # if isinstance(read_student_search, str):
    #     print(read_student_search)
    #     return
    all_answer = []
    questions = [
        item
        for data in read_student_search
        for value in data.values() if isinstance(value, list)
        for item in value
    ]

    for item in tqdm(questions, desc="generate_answer"):

        sources = item["retrieved_sources"]
        texts = answer_generate.read_texts_chunks(sources)
        prompt = answer_generate.create_prompt(item["question"], texts)
        answer = answer_generate.generate_answer(prompt).strip()

        all_answer.append(MinimalAnswer(
            question_id=item["question_id"],
            question=item["question"],
            retrieved_sources=sources,
            answer=answer,
        ))

    student_result_answer = StudentSearchResultsAndAnswer(
        search_results=all_answer,
        k=1
    )
    create_search_results(student_result_answer,
                          save_directory, student_path.name)
    return ("Generate answers for a dataset, producing a"
            "StudentSearchResultsAndAnswerJSON file.")


def evaluate(student_search_results_path: str,
             dataset_path: str) -> str | float:
    """ this function for calculate the correct chunks
    path by compare the student_search_result with dataset
    we have before, for dataset_code must
    the result >= 50% = 0.50 and for dataset docs result >=80% = 0.80"""
    load_question = Load_question()

    student_path = Path(student_search_results_path)
    load_path = Path(dataset_path)
    if not student_path.is_file():
        return ("Error: student_search_results_path must be a file")
    if not load_path.is_file():
        return ("Error: dataset_path must be a file")

    read_student_search = load_question.read_seach_file(student_path)
    read_dataset = load_question.read_files(load_path)
    # if isinstance(read_student_search, str):
    #     print(read_student_search)
    #     return
    # if isinstance(read_dataset, str):
    #     print(read_dataset)
    #     return
    s_data = []
    # print(read_student_search)
    for p in read_student_search:
        student_data = {}
        for k in p.values():

            if isinstance(k, list):
                for q in k:
                    # print(q)
                    if q["question_id"]:
                        question_id = q.get("question_id")
                    if q["question"]:
                        question = q.get("question")
                    if q["retrieved_sources"]:
                        retrieved_data = q.get("retrieved_sources")
                    student_data = ({"question_id": question_id,
                                     "question": question,
                                     "source": retrieved_data})
                    s_data.append(student_data)
    # print("lawal sala")
    dataset_corr = []
    for t in read_dataset:
        data_ques_dict = {}

        for k in t:
            if isinstance(k, list):
                for i in k:
                    if i.question_id:
                        cor_id = i.question_id
                    if i.question:
                        cor_question = i.question
                    if i.sources:
                        cor_source = i.sources
                    data_ques_dict = ({
                        "question_id": cor_id,
                        "question": cor_question,
                        "source": cor_source})
                    dataset_corr.append(data_ques_dict)

    data_ques = []
    for k in s_data:
        correct_q = []
        for p in dataset_corr:
            if k["question_id"] == p["question_id"]:
                for sdt in k["source"]:
                    for crt in p["source"]:
                        # print(type(crt))
                        if sdt.get("file_path") == crt.file_path:
                            sdt_last = sdt.get("last_character_index")
                            crt_last = crt.last_character_index
                            sdt_first = sdt.get("first_character_index")
                            crt_first = crt.first_character_index
                            intersection = (max(0, min(sdt_last, crt_last) -
                                                max(sdt_first, crt_first)))
                            union = (max(sdt_last, crt_last) -
                                     min(sdt_first, crt_first))
                            result = intersection / union
                            if (result >= 0.05 and
                                    k["question_id"] not in correct_q):
                                correct_q.append(k["question_id"])

                rest = len(correct_q) / len(p["source"])
                data_ques.append({"question": k["question"],
                                  "recall": rest})

    final = sum([d["recall"] for d in data_ques]) / len(data_ques)
    return (final)


if __name__ == "__main__":

    try:
        start = time.perf_counter()
        tokenizer = Tokenizer()
        load_question = Load_question()
        retriever = Retriever()
        indexstor = Indexstorage()
        indexbm25 = Indexbm25()
        answer_generate = Answer_generate()
        fire.Fire()
        end = time.perf_counter()

        print(f"Retrieval: {end - start:.2f} seconds")
    except KeyboardInterrupt as error:
        print(error)
