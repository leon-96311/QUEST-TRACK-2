"""고양이 시트(art/sheet.png)를 네 장으로 잘라 art/frames/ 에 저장한다.

시트는 2×2 칸이다. 한 번만 실행하면 된다:
    python week-03/cut.py
"""
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
SHEET = HERE / "art" / "sheet.png"
OUT_DIR = HERE / "art" / "frames"

# (열, 행) → 저장할 이름
CELLS = {
    (0, 0): "happy.png",    # 왼쪽 위: 두 손 든 신난 모습
    (1, 0): "typing1.png",  # 오른쪽 위: 한 손 타자
    (0, 1): "typing2.png",  # 왼쪽 아래: 손 흔들며 타자
    (1, 1): "sleep.png",    # 오른쪽 아래: 잠 (Zzz)
}


def main():
    sheet = Image.open(SHEET).convert("RGBA")  # 투명 배경 유지
    cell_w = sheet.width // 2
    cell_h = sheet.height // 2
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    for (col, row), name in CELLS.items():
        box = (col * cell_w, row * cell_h, (col + 1) * cell_w, (row + 1) * cell_h)
        sheet.crop(box).save(OUT_DIR / name)
        print(f"{name}: {cell_w}x{cell_h}")


if __name__ == "__main__":
    main()
