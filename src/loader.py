from pathlib import Path
from .models import SourceFile


class Loader:
    """ this class  for read the files and create sourcefile model"""
    def loader_path(self, folder_vllm: str | Path) -> list:
        """ this method for load the files and read the contexts"""
        list_files = []

        for file in Path(folder_vllm).rglob("*"):
            if file.suffix in {'.py', '.md', '.txt'}:
                list_files.append(file.as_posix())
        return (list_files)

    def create_sources_files(self,
                             py_file_list: list[str]) -> list[SourceFile]:
        """ this method for create SourceFIle model for rach file """
        all_sources = []
        for k in py_file_list:
            try:
                path_obj = Path(k)
                with open(path_obj, "r", encoding="utf-8") as file:
                    lines = file.read()
                source = SourceFile(path=path_obj.as_posix(), text=lines)
                all_sources.append(source)
            except Exception as er:
                print(f"Error reading {k}: {er}")
        return (all_sources)
