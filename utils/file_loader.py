import os

def load_txt_file(filename: str, default: str = "") -> str:
    """
    loads instruction or description text from a given file path.

    Args:
        filename(str): path to the file to read
        default(str): default string to return if the file is not given

    Returns:
        str: The file contents if successful or the fallback default
    """

    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
        
    except FileNotFoundError:
        print(f"[Advertencia] Archivo no encontrado: {filename}, Using default")
    
    except Exception as e:
        print(f"[Error] Error al cargar {filename}: {e}")

    return default