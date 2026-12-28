from pathlib import Path
from pydantic import BaseModel


def create_search_results(data: BaseModel, save_directory: str | Path,
                          file_path: str | Path) -> None:
    """ this function for create the output files"""
    json_data = data.model_dump_json(indent=4)
    output_path = Path(save_directory) / file_path
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json_data, encoding="utf_8")
