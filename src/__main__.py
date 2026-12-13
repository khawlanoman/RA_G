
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

    # lower_text = tokenizer.convert_to_lower(chunk_files)
    # clean_text = tokenizer.remove_punctuate(lower_text)
    dup = tokenizer.lower_duplicate_stop_words(chunk_files)
    # create_tokens = tokenizer.create_list_tokens(dup)
    # stop_words = tokenizer.remove_stop_words(create_tokens)
    # duplicate_remove= tokenizer.remove_duplicate(stop_words)

   
    s_files_q = load_question.loade_question(question_folder)

    read_question = load_question.read_files(s_files_q)
    convert_question = tokenizer.convert_to_lower_question(read_question)
    clean_questions = tokenizer.remove_punctuate(convert_question)

    # dup_q = tokenizer.lower_duplicate_stop_words(read_question)
    
    questions_tokens =tokenizer.create_list_tokens(clean_questions)
    print(questions_tokens)
    # print(questions_tokens)
    score_t = retriever.search_b_indexing(questions_tokens,dup, chunk_files)
    #print(questions_tokens)
