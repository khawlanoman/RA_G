from langchain_text_splitters import RecursiveCharacterTextSplitter, Language
from pathlib import Path
from .models import SourceChunk
from tqdm import tqdm


class Chunker:
    """ this class is for chunking part"""

    def create_splitter(self, file: SourceChunk,
                        chunk_size: int) -> RecursiveCharacterTextSplitter:
        """ this methods for split the context of files
        to chunks this for python files"""
        file_surf = Path(file.path).suffix

        if file_surf == ".py":
            splitter = RecursiveCharacterTextSplitter.from_language(
                language=Language.PYTHON,
                chunk_size=chunk_size,
                chunk_overlap=200,
                keep_separator=True,
                add_start_index=True,
                strip_whitespace=False
            )
        elif file_surf in {".md", ".txt"}:
            splitter = RecursiveCharacterTextSplitter.from_language(
                language=Language.MARKDOWN,
                chunk_size=chunk_size,
                chunk_overlap=200,
                keep_separator=True,
                add_start_index=True,
                strip_whitespace=False
            )
        return (splitter)

    def create_splitters_sources(self, source_files: dict,
                                 chunk_size: int) -> list:
        """ this methods for split the context of files
        to chunks this for markdown files"""
        sources_chunks = []
        for file in tqdm(source_files, desc="Chunking", unit="file"):
            splitter = self.create_splitter(file, chunk_size)
            documents = splitter.create_documents(
                    [file.text],
                    metadatas=[{"source": str(file.path)}])
            for doc in documents:

                last_idx = (doc.metadata["start_index"]
                            + len(doc.page_content)) - 1
                chunk = SourceChunk(path=file.path,
                                    first_index=doc.metadata["start_index"],
                                    last_index=last_idx,
                                    text=doc.page_content
                                    )
                sources_chunks.append(chunk)
        return sources_chunks
