from pathlib import Path
import zipfile


def extract_zip(zip_path: str, output_dir: str):
    zip_path = Path(zip_path)
    output_dir = Path(output_dir)

    output_dir.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(zip_path, 'r') as z:
        z.extractall(output_dir)

    print(f"Extracted: {zip_path.name}")