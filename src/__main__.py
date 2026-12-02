
from .loader import Loader
from .chunker import Chunker
from .tokenizer import Tokenizer

if __name__ == "__main__":
    folder_vllm ="./data/raw/vllm-0.10.1"

    files= Loader.loader_path(folder_vllm)
    chunker = Chunker()
    tokenizer =  Tokenizer()
    source_files = Loader.create_sources_files(files)
    chunk_files = chunker.create_splitters_sources(source_files)
    
    lower_text = tokenizer.convert_to_lower(chunk_files)
    clean_text = tokenizer.remove_punctuate(lower_text)
    create_tokens = tokenizer.create_list_tokens(clean_text)
    print(create_tokens)
