"""Install project-owned content into a fresh VCMI source checkout."""
import json
import shutil
import sys
import zipfile
from pathlib import Path

distribution = Path(__file__).resolve().parent
engine = Path(sys.argv[1]).resolve()
mods = engine / "Mods"
artifacts = mods / "kingdom-evolution"
menu = mods / "ke07-menu-pl"
if not (engine / "CMakeLists.txt").is_file() or not mods.is_dir():
    raise SystemExit("Pass a VCMI source checkout")
if artifacts.exists() or menu.exists():
    raise SystemExit("Use a fresh checkout without Kingdom Evolution content")

shutil.copytree(distribution.parent / "generated/kingdom-evolution", artifacts)
shutil.copytree(distribution / "menu", menu)
with zipfile.ZipFile(distribution / "artwork.zip") as archive:
    for member in archive.infolist():
        if member.is_dir():
            continue
        target = (mods / member.filename).resolve()
        if not any(target.is_relative_to(folder / "Content") for folder in (artifacts, menu)):
            raise ValueError(f"Unexpected artwork path: {member.filename}")
        target.parent.mkdir(parents=True, exist_ok=True)
        with archive.open(member) as source, target.open("xb") as output:
            shutil.copyfileobj(source, output)

definitions = json.loads((artifacts / "Content/config/artifacts.json").read_text())
if len(definitions) != 65:
    raise ValueError("Expected 65 artifact definitions")
for entry in definitions.values():
    for field, asset in entry["graphics"].items():
        folder = "Sprites" if field == "map" else "Data"
        if not (artifacts / "Content" / folder / asset).is_file():
            raise ValueError(f"Missing artifact graphic: {asset}")
menu_config = json.loads((menu / "Content/config/mainmenu.json").read_text())
background, = menu_config["window"]["background"]
if not (menu / "Content/Data" / background).is_file():
    raise ValueError(f"Missing menu background: {background}")

shutil.copytree(distribution / "documentation", artifacts / "Documentation")
shutil.copy(distribution / "README.md", artifacts / "Documentation")
print("Packaged 65 artifact definitions, 195 graphics, static menu and PL documentation")
