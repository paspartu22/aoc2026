import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "day00"


def day_number() -> int:
    if len(sys.argv) > 1:
        try:
            day = int(sys.argv[1])
        except ValueError:
            raise SystemExit("День должен быть числом от 1 до 25")
    else:
        today = date.today()
        if today.month != 12 or not 1 <= today.day <= 25:
            raise SystemExit("Сейчас не адвент. Укажи день: python create_new_day.py 1")
        day = today.day
    if not 1 <= day <= 25:
        raise SystemExit("День должен быть числом от 1 до 25")
    return day


def main() -> None:
    if not TEMPLATE.is_dir():
        raise SystemExit(f"Нет шаблона {TEMPLATE}")

    dest = ROOT / f"day{day_number():02d}"
    dest.mkdir(exist_ok=True)

    copied = []
    for src in TEMPLATE.iterdir():
        if not src.is_file():
            continue
        target = dest / src.name
        if target.exists():
            continue
        shutil.copy2(src, target)
        copied.append(src.name)

    if copied:
        print(f"{dest.name}: скопировано {', '.join(copied)}")
    else:
        print(f"{dest.name}: уже есть, новые файлы не копировались")


if __name__ == "__main__":
    main()
