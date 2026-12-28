import pickle
from pathlib import Path


class Indexstorage:

    def save_data(self, data: list, file_path: str | Path) -> None:
        try:
            with open(file_path, "wb") as file:
                pickle.dump(data, file)
        except Exception as er:
            print(f"{er}")

    def load_data(self, file_path: str | Path) -> None:
        try:
            with open(file_path, "rb") as f:
                data = pickle.load(f)
            return data
        except Exception as er:
            print(f"{er}")
