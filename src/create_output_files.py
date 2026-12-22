from pathlib import Path

def create_search_results(data,save_directory,file_path) -> None:
    json_data = data.model_dump_json(indent=4)
    # print(json_data)
    output_path = Path(save_directory) /file_path
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json_data, encoding="utf_8")