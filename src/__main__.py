
from .loader import Loader
from .chunker import Chunker

if __name__ == "__main__":
    folder_vllm ="./data/raw/vllm-0.10.1"

    files= Loader.loader_path(folder_vllm)
    chunker = Chunker()
    source_files = Loader.create_sources_files(files)
    chunk_files = chunker.create_splitters_sources(source_files)
