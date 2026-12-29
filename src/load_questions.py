from pathlib import Path
from .models import RagDataset
from pydantic import ValidationError
import json


class Load_question:
    """ this class reads questions """
    def read_files(self, list_files: str | Path) -> RagDataset | str:
        """ this method for read the question's file """
        try:
            files_content = []
            with open(list_files, 'r') as file:
                lines = json.load(file)
                files_content.append(lines)
                # print(files_content)
                dataset = RagDataset.model_validate(lines)
                # print(files_content)
            return (dataset)
        except ValidationError as error:
            f_error = error.errors()[0]
            return (f"ERROR:{type(error).__name__}: {list_files}\n"
                    f"{'.'.join(map(str, f_error['loc']))} - {f_error['msg']}")

    def read_seach_file(self, list_files: str | Path) -> RagDataset | str:
        """ this method for read the question's file """
        try:
            files_content = []
            with open(list_files, 'r') as file:
                lines = json.load(file)
                files_content.append(lines)
                # print(files_content)
                # dataset = RagDataset.model_validate(lines)
                # print(files_content)
            return (files_content)
        except ValidationError as error:
            f_error = error.errors()[0]
            return (f"ERROR:{type(error).__name__}: {list_files}\n"
                    f"{'.'.join(map(str, f_error['loc']))} - {f_error['msg']}")
