import pickle
from pathlib import Path


class Indexstorage:
    """ this class for save and load the data of indexing part """
    def save_data(self, data: list, file_path: str | Path) -> None:
        """ this method for save the data """
        try:
            path = Path(file_path)
            path.parent.mkdir(parents=True, exist_ok=True)
            with open(path, "wb") as file:
                pickle.dump(data, file)
        except Exception as er:
            print(f"{er}")

    def load_data(self, file_path: str | Path) -> None:
        """ this method for load the data """
        try:
            with open(file_path, "rb") as f:
                data = pickle.load(f)
            return data
        except Exception as er:
            print(f"{er}")
