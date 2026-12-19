import pickle

class Indexstorage:

    def save_data(self,data,file_path) -> None:
        try:
            with open(file_path, "wb") as file:
                pickle.dump(data, file)
        
        except Exception as er:
            print(f"{er}")
    
    def load_data(self,file_path) ->  None:
        try:
            with open(file_path,"rb") as f:
                data = pickle.load(f)
            return data
        except Exception as er:
            print(f"{er}")