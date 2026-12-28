from pathlib import Path
import json


class Load_question:

    def read_files(self, list_files: str | Path) -> list:
        try:
            files_content = []
            with open(list_files, 'r') as file:
                lines = json.load(file)
                files_content.append(lines)
            return (files_content)
        except Exception as er:
            print(er)
