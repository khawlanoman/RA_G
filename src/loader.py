from pathlib import Path
from .models import SourceFile


class Loader:

   def loader_path(folder_vllm) -> None:

      list_files = []

      for  file in Path(folder_vllm).rglob("*"):
         if file.suffix in {'.py', '.md', '.txt'}:
            list_files.append(file.as_posix())
      # print(list_files)
      return(list_files)


   def create_sources_files(py_file_list:list) -> None:

      try:
         all_sources = []

         for k in py_file_list:

            with open(k, "r") as file:
               lines = file.read()
            source = SourceFile(path=file.name, text=lines)
            all_sources.append(source)
         return all_sources
      except Exception as er:
         print(er)