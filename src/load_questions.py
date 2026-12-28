from pathlib import Path
import json


class Load_question:
    """ this class for read questions """
    def read_files(self, list_files: str | Path) -> list:
        """ this method for read the question's file """
        try:
            files_content = []
            with open(list_files, 'r') as file:
                lines = json.load(file)
                files_content.append(lines)
            return (files_content)
        except Exception as er:
            print(er)
            return
