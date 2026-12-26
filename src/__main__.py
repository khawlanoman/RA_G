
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

def index(max_chunk_size=2000) -> None:
    folder_vllm ="./data/raw/vllm-0.10.1"
    pkl_file = "./data/processed/bm25_storeindex.pkl"
    files= Loader.loader_path(folder_vllm)
    chunker = Chunker()
    tokenizer =  Tokenizer()
    source_files = Loader.create_sources_files(files)
    chunk_files = chunker.create_splitters_sources(source_files,2000)
    list_tokens = []

    for i in tqdm(chunk_files,desc="Tokenizing",unit="chunk" ):
        list_tokens.append(tokenizer.tokenize(i.text))

    score_t = indexbm25.load_bm25(list_tokens)
    data = [score_t,chunk_files]
    save_data = indexstor.save_data(data,pkl_file)
    load_data = indexstor.load_data(pkl_file)
   
    return ("Ingestion complete! Indices saved under data/processed/bm25_storeindex.pkl")


def search(query, k= 1) -> None:
    pkl_file = "./data/processed/bm25_storeindex.pkl"
   
    list_query =[{'rag_questions': [{"question_id":"q1",
       "question": query
    }]}]
    question_list = tokenizer.questions_list(list_query)
    load = retriever.search_b_indexing( question_list, indexstor, pkl_file, k)

    student_results = retriever.build_student_results(load,k)
    result = student_results.search_results
    for i in result:
        re=i.retrieved_sources
        for  k in re:
            print(f"{k.file_path}  [{k.first_character_index}:{k.last_character_index}]")
    # return ()
    # return(f"{student_results.min_source} [{student_results.first_character_index}:{student_results.last_character_index}]\n")



def search_dataset(dataset_path, k, save_directory) -> None:
    pkl_file = "./data/processed/bm25_storeindex.pkl"
   
    input_path = Path(dataset_path)
    read_question = load_question.read_files(dataset_path)
    # ->
    convert_question = tokenizer.convert_to_lower_question(read_question)
    question_list = tokenizer.questions_list(read_question)
    load = retriever.search_b_indexing( question_list, indexstor, pkl_file, k)

    student_results = retriever.build_student_results(load,k)
    create_search_results(student_results, save_directory,input_path.name)
    return(f"Saved student_search_results to {save_directory}{input_path.name}")


def answer(query, k =1) -> None:
    pkl_file = "./data/processed/bm25_storeindex.pkl"
    list_query =[{'rag_questions': [{"question_id":"q1",
       "question": query
    }]}]
    question_list = tokenizer.questions_list(list_query)
    load = retriever.search_b_indexing( question_list, indexstor, pkl_file, k)

    for d in load:
        chunk_text = []
        quest = ""
        result = []
        all_answer = []
        for k, v in  d.items():
            if k == "question_id":
                id_q = v
            if k == "question":
                quest = v 
            if k == "results":
                min_source =retriever.build_minimal_sources(v)
                for i in v:
                    chunk_text.append(i.text)
                    
                result.append(v)

        # print(min_source)
        min_source_model = retriever.build_search_result(id_q,quest,min_source)
        create_prompt = answer_generate.create_prompt(quest,chunk_text)
        generate_answer = answer_generate.generate_answer(create_prompt)
        clean_answer = generate_answer.strip()
    return  clean_answer

def answer_dataset(student_search_results_path , save_directory) -> None:
    pkl_file = "./data/processed/bm25_storeindex.pkl"
   
    input_path = Path(student_search_results_path)
    read_question = load_question.read_files(student_search_results_path)
    # ->
    convert_question = tokenizer.convert_to_lower_question(read_question)
    question_list = tokenizer.questions_list(read_question)
    load = retriever.search_b_indexing( question_list, indexstor, pkl_file, k = 1)
    all_answer = []
    for d in tqdm(load,desc="Generate Answers",unit="text" ):
        chunk_text = []
        quest = ""
        result = []
        
        for k, v in  d.items():
            if k == "question_id":
                id_q = v
            if k == "question":
                quest = v 
            if k == "results":
                min_source =retriever.build_minimal_sources(v)
                for i in v:
                    chunk_text.append(i.text)
                    
                result.append(v)
        # print(min_source)
        min_source_model = retriever.build_search_result(id_q,quest,min_source)
        create_prompt = answer_generate.create_prompt(quest,chunk_text)
        generate_answer = answer_generate.generate_answer(create_prompt)
        clean_answer = generate_answer.strip()
        answer_model = MinimalAnswer(
            question_id=min_source_model.question_id,
            question= min_source_model.question,
            retrieved_sources=min_source_model.retrieved_sources,
            answer=clean_answer
        )
        all_answer.append(answer_model)
        # print("hna:",all_answer)
    student_result_answer =  StudentSearchResultsAndAnswer(
        search_results=all_answer,
        k = 1
    )
    create_search_results(student_result_answer, save_directory,input_path.name)
    return ("Generate answers for a dataset, producing a StudentSearchResultsAndAnswerJSON file.")


def evaluate(student_search_results_path, dataset_path) -> None:
    load_question = Load_question()

    student_path = Path(student_search_results_path)
    load_path = Path(dataset_path)
    read_student_search= load_question.read_files(student_path)
    read_dataset= load_question.read_files(load_path)
    # print(read_student_search)
    s_data = []
    for q in read_student_search:
        student_data = {}
        for k in q.values():
            if isinstance(k,list):
                for l in k :
                    if l["question_id"]:
                        question_id = l.get("question_id")
                    if l["question"]:
                        question = l.get("question")
                    if l["retrieved_sources"]:
                        retrieved_data= l.get("retrieved_sources")
                    student_data=({"question_id":question_id,
                        "question":question,
                        "source":retrieved_data})
                    s_data.append(student_data)

    # print(s_data)
    dataset_corr= []
    for l in read_dataset:
        data_ques={}
        for k in l.values():
            for i in k:
                # print(i.keys())
                if i["question_id"]:
                    cor_id = i.get("question_id")
                if i["question"]:
                    cor_question = i.get("question")
                if i["sources"]:
                    cor_source = i.get("sources")
                data_ques=({
                    "question_id":cor_id,
                    "question":cor_question,
                    "source":cor_source})
                dataset_corr.append(data_ques)
    # print(dataset_corr)
    data_ques=[]
    for k in s_data:
        correct_q = []
        
        for l in dataset_corr:
                
            if k["question_id"] == l["question_id"]:
                for student in k["source"]:  
                    for correct in l["source"]:  
                        if student.get("file_path") == correct.get("file_path"):
                            student_last = student.get("last_character_index")
                            correct_last = correct.get("last_character_index")
                            student_first = student.get("first_character_index")
                            correct_first = correct.get("first_character_index")
                            intersection = max(0, min(student_last, correct_last) - max(student_first, correct_first))
                            union = max(student_last, correct_last) - min(student_first, correct_first)
                            result = intersection / union
                            if result >= 0.05 and k["question_id"] not in correct_q:
                                correct_q.append(k["question_id"])          
    # print(correct_q)
                rest =  len(correct_q) / len(l["source"])
                data_ques.append({"question":k["question"],"recall":rest})
                break
    # print(data_ques)
    final = sum([d["recall"] for d in data_ques]) / len(data_ques)           
    print(final)      
    # print("Evaluation complete! Check the output for correctness of retrieved sources.")

if __name__ == "__main__":
    tokenizer =  Tokenizer()
    load_question = Load_question()
    retriever = Retriever()
    indexstor = Indexstorage()
    indexbm25 = Indexbm25()
    answer_generate = Answer_generate()

    # question_folder = "./data/datasets/UnansweredQuestions"
    # pkl_file = "./data/processed/bm25_storeindex.pkl"
    fire.Fire()
