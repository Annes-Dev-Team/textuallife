from pathlib import Path

def get_resource(filename):
    return str(Path(__file__).parent / "assets" / filename)
