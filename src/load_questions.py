from pathlib import Path
import json
class Load_question:

    def loade_question(self, folder_questions) -> None:
        list_files = []
        # print(folder_questions)
        for f in Path(folder_questions).rglob("*.json"):
            if f.name in {'dataset_code_public.json','dataset_docs_public.json'}:
                list_files.append(f.as_posix())
            # print(f)
        return (list_files)
    
    def read_files(self, list_files) -> None:
        try:
            files_content = []
            # for f in list_files:
            with open(list_files, 'r') as file:
                lines = json.load(file)
                files_content.append(lines)
            return (files_content)
        except Exception as er:
            print(er)