import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QFileDialog, QComboBox
)

from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt

from PIL import Image


class ImageConverter(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Image Converter")
        self.setMinimumSize(900, 600)

        self.image_path = None

        self.init_ui()
        self.style_ui()

    def init_ui(self):

        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(40, 40, 40, 40)

        title = QLabel("Image Converter")
        title.setObjectName("title")

        subtitle = QLabel("Convert images to PNG, JPG, WEBP, ICO and more")
        subtitle.setObjectName("subtitle")

        self.preview = QLabel("Drop Image Here\nor Click Upload")
        self.preview.setObjectName("preview")
        self.preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview.setFixedHeight(350)

        self.preview.mousePressEvent = self.open_image

        format_layout = QHBoxLayout()

        self.format_select = QComboBox()
        self.format_select.addItems([
            "PNG",
            "JPG",
            "WEBP",
            "ICO",
            "BMP"
        ])

        self.convert_btn = QPushButton("Convert & Save")
        self.convert_btn.clicked.connect(self.convert_image)

        format_layout.addWidget(self.format_select)
        format_layout.addWidget(self.convert_btn)

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(self.preview)
        layout.addLayout(format_layout)

        self.setLayout(layout)

        self.setAcceptDrops(True)

    def style_ui(self):

        self.setStyleSheet("""

        QWidget{
            background:#0f172a;
            color:white;
            font-family:Segoe UI;
        }

        #title{
            font-size:32px;
            font-weight:600;
        }

        #subtitle{
            color:#94a3b8;
        }

        #preview{
            border:2px dashed #334155;
            border-radius:12px;
            font-size:16px;
            color:#94a3b8;
        }

        QPushButton{
            background:#2563eb;
            border:none;
            padding:10px 18px;
            border-radius:8px;
        }

        QPushButton:hover{
            background:#3b82f6;
        }

        QComboBox{
            background:#1e293b;
            border:1px solid #334155;
            padding:8px;
            border-radius:8px;
        }

        """)

    def open_image(self, event):

        file, _ = QFileDialog.getOpenFileName(
            self,
            "Open Image",
            "",
            "Images (*.png *.jpg *.jpeg *.webp *.bmp)"
        )

        if file:
            self.load_image(file)

    def load_image(self, path):

        self.image_path = path

        pixmap = QPixmap(path)

        pixmap = pixmap.scaled(
            400,
            300,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )

        self.preview.setPixmap(pixmap)

    def convert_image(self):

        if not self.image_path:
            return

        format_selected = self.format_select.currentText().lower()

        save_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Image",
            f"converted.{format_selected}",
            f"{format_selected.upper()} Files (*.{format_selected})"
        )

        if save_path:

            img = Image.open(self.image_path)

            if format_selected == "jpg":
                img = img.convert("RGB")

            img.save(save_path)

    def dragEnterEvent(self, event):

        if event.mimeData().hasUrls():
            event.accept()

    def dropEvent(self, event):

        file = event.mimeData().urls()[0].toLocalFile()
        self.load_image(file)


app = QApplication(sys.argv)

window = ImageConverter()
window.show()

sys.exit(app.exec())