from .loader import Loader
from langchain_text_splitters import RecursiveCharacterTextSplitter, Language
from pathlib import Path
from .models import SourceChunk
class Chunker:

    def create_splitter(self,file) -> None:
        file_surf = Path(file.path).suffix

        if file_surf == ".py":
            splitter = RecursiveCharacterTextSplitter.from_language(
                language=Language.PYTHON,
                chunk_size=2000,
                chunk_overlap=10,
                keep_separator=True,
                add_start_index = True
            )
        elif file_surf in {".md",".txt"}:
            splitter = RecursiveCharacterTextSplitter.from_language(
                language=Language.MARKDOWN,
                chunk_size=2000,
                chunk_overlap=0,
                keep_separator=True,
                add_start_index = True
            )
        return(splitter)

    # def split_file(file) -> list[MinimalSource]:
    #     pass
    def create_splitters_sources(self,source_files) -> None:
        sources_chunks = []
        for file in  source_files:
            splitter = self.create_splitter(file)
            documents = splitter.create_documents(
                    [file.text],
                    metadatas=[{"source": str(file.path)}])
            for doc in documents:
                # print("path:",file.path)
                # print("start_index:",doc.metadata["start_index"])
                last_idx = (doc.metadata["start_index"] + len(doc.page_content)) -1
                # print("last_index:",last_idx)
                # print("text:",doc.page_content)

                chunk = SourceChunk(path=file.path,
                                    first_index= doc.metadata["start_index"],
                                    last_index= last_idx,
                                    text= doc.page_content
                                    )
                sources_chunks.append(chunk)
        return sources_chunks

 
