
from .loader import Loader
from .chunker import Chunker
from .tokenizer import Tokenizer
from .load_questions import Load_question
from .retriever import Retriever

if __name__ == "__main__":
    folder_vllm ="./data/raw/vllm-0.10.1"
    question_folder = "./data/datasets/UnansweredQuestions"
    files= Loader.loader_path(folder_vllm)
    chunker = Chunker()
    tokenizer =  Tokenizer()
    load_question = Load_question()
    retriever = Retriever()

    source_files = Loader.create_sources_files(files)
    chunk_files = chunker.create_splitters_sources(source_files)
    list_tokens = []
    # for i in chunk_files:
    #     chunk = tokenizer.tokenize((i.text))
    #     list_tokens.append(chunk)

    for i in chunk_files:
        combined_text = f"{i.path}\n{i.text}"
        list_tokens.append(tokenizer.tokenize(combined_text))
    
    s_files_q = load_question.loade_question(question_folder)

    read_question = load_question.read_files(s_files_q)
    convert_question = tokenizer.convert_to_lower_question(read_question)
    # clean_questions = tokenizer.convert_to_lower(convert_question)

    q_list = []
    for q in convert_question:
       q_list.append(tokenizer.tokenize(q))

    # print("Questions:", q_list)
    score_t = retriever.search_b_indexing(q_list,list_tokens, chunk_files)
  
