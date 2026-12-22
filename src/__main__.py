
from .loader import Loader
from .chunker import Chunker
from .tokenizer import Tokenizer
from .load_questions import Load_question
from .retriever import Retriever
from .index_bm25 import Indexbm25
from .index_storage import Indexstorage
from .answer_generate import Answer_generate

if __name__ == "__main__":
    folder_vllm ="./data/raw/vllm-0.10.1"
    question_folder = "./data/datasets/UnansweredQuestions"
    pkl_file = "./data/processed/bm25_storeindex.pkl"
    files= Loader.loader_path(folder_vllm)
    chunker = Chunker()
    tokenizer =  Tokenizer()
    load_question = Load_question()
    retriever = Retriever()
    indexstor = Indexstorage()
    indexbm25 = Indexbm25()
    answer_generate = Answer_generate()

    source_files = Loader.create_sources_files(files)
    chunk_files = chunker.create_splitters_sources(source_files)
    list_tokens = []

    for i in chunk_files:
        list_tokens.append(tokenizer.tokenize(i.text))
    
    s_files_q = load_question.loade_question(question_folder)

    read_question = load_question.read_files(s_files_q)
    convert_question = tokenizer.convert_to_lower_question(read_question)

    # q_list = []
    # for q in convert_question:
    #    q_list.append()


    score_t = indexbm25.load_bm25(list_tokens)
   
    data = [score_t,chunk_files]

    save_data = indexstor.save_data(data,pkl_file)
    
    question_list = tokenizer.questions_list(read_question)
    load = retriever.search_b_indexing( question_list, indexstor, pkl_file, k=5)
    
    # print("student+result:",retriever.build_student_results(load))
    # print("minimal source:",retriever.build_minimal_sources(load[0]["result:"]))
    # print("search result:",retriever.build_search_result(load[0]["question_id"],
    #                                                      load[0]["question:"],
    #                                                      retriever.build_minimal_sources(load[0]["result:"])))


    for d in load:
        chunk_text = []
        quest = ""
        for k, v in  d.items():

            if k == "question":
                quest = v 
            if k == "results":
                for i in v:
                    chunk_text.append(i.text)
        # print(chunk_text)
        create_prompt = answer_generate.create_prompt(quest,chunk_text)
        generate_answer = answer_generate.generate_answer(create_prompt)
        break 