from pathlib import Path

def validate_school_folder(folder):

    folder = Path(folder)

    data = folder / "Data"
    photos = folder / "Photos"
    design = folder / "Design"

    return {
        "Data": data.exists(),
        "Photos": photos.exists(),
        "Design": design.exists()
    }