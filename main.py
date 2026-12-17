import os
from pathlib import Path

RECIPE = """Iced Matcha Latte (1 glass)

4g ceremonial matcha
60g water, 75°C
150g cold milk
10g honey
120g ice

1. Sift matcha into a bowl. Add water; whisk in a fast W motion for 20 seconds, until no lumps remain and a light foam forms.
2. Stir honey into the warm matcha — it dissolves instantly.
3. Fill a glass with ice and milk. Pour matcha slowly over the back of a spoon for clean layers; stir before drinking.

Tip: never use boiling water — above 80°C matcha turns bitter; 75°C keeps it sweet and bright.
"""


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
