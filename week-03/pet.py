"""고양이 데스크톱 펫.

실행:
    python week-03/pet.py
"""
import sys
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QApplication, QLabel

# ── 바꾸기 쉬운 숫자 ─────────────────────────────
SIZE = 150    # 펫 크기 (픽셀, 한 변)
MARGIN = 16   # 화면 가장자리에서 떨어진 거리 (픽셀)
# ────────────────────────────────────────────────

FRAMES_DIR = Path(__file__).resolve().parent / "art" / "frames"


def load_frame(name, ratio):
    """frames 폴더의 그림 한 장을 펫 크기로 줄여서 불러온다."""
    pixmap = QPixmap(str(FRAMES_DIR / f"{name}.png"))
    side = round(SIZE * ratio)  # 고해상도 화면에서도 흐리지 않게
    pixmap = pixmap.scaled(side, side, Qt.KeepAspectRatio, Qt.SmoothTransformation)
    pixmap.setDevicePixelRatio(ratio)
    return pixmap


class Pet(QLabel):
    def __init__(self):
        super().__init__()
        # 테두리 없음 + 항상 위
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        # 투명 배경 (고양이만 보이게)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setFixedSize(SIZE, SIZE)

        ratio = self.screen().devicePixelRatio()
        self.setPixmap(load_frame("typing1", ratio))

        self.move_to_corner()

    def move_to_corner(self):
        """화면 오른쪽 아래, 작업 표시줄 바로 위로 옮긴다."""
        area = self.screen().availableGeometry()  # 작업 표시줄을 뺀 영역
        x = area.right() - SIZE - MARGIN
        y = area.bottom() - SIZE - MARGIN
        self.move(x, y)


def main():
    app = QApplication(sys.argv)
    pet = Pet()
    pet.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
