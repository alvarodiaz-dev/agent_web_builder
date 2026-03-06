from pathlib import Path
import datetime

def write_to_file(content: str) -> dict:
    """
    Writes the given HTML/CSS/JS content to a timestamped HTML file.

    Args:
        content(str): Full HTML content as a string to be saved to file

    Returns:
        dict: A dictionary containing the status and generated filename
    """

    timestamp = datetime.datetime.now().strftime("%y%m%d_%H%M%S")

    filename = f"output/{timestamp}_generated_page.html"

    Path("output").mkdir(exist_ok=True)

    Path(filename).write_text(content, encoding="utf-8")

    return{
        "status": "success",
        "file": filename
    }