# main.py
import sys
import os
import requests
from PyQt6 import QtWidgets, QtCore
from PyQt6.QtCore import pyqtSignal
from api import Ui_MainWindow   # file api.py bạn đã có

class TranslateWorker(QtCore.QThread):
    finished = pyqtSignal(str)
    error = pyqtSignal(str)

    def __init__(self, text, source, target, url):
        super().__init__()
        self.text = text
        self.source = source
        self.target = target
        self.url = url

    def run(self):
        try:
            payload = {
                "q": self.text,
                "source": self.source,
                "target": self.target,
                "format": "text"
            }
            resp = requests.post(self.url, json=payload, timeout=15)
            resp.raise_for_status()
            data = resp.json()
            # LibreTranslate trả {'translatedText': '...'}
            translated = data.get("translatedText") if isinstance(data, dict) else str(data)
            self.finished.emit(translated)
        except Exception as e:
            # trả error message ngắn gọn
            self.error.emit(str(e))

class MainApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        # chỗ để hướng dẫn nhanh
        self.ui.lineEdit.setPlaceholderText("source (e.g. vi) or leave empty for auto")
        self.ui.lineEdit_3.setPlaceholderText("target (e.g. en)")
        self.ui.lineEdit_4.setReadOnly(True)

        self.ui.pushButton.clicked.connect(self.on_translate)
        self.worker = None

    def on_translate(self):
        text = self.ui.lineEdit_2.text().strip()
        if not text:
            self.ui.lineEdit_4.setText("Nhập văn bản để dịch.")
            return

        source = self.ui.lineEdit.text().strip() or "auto"
        target = self.ui.lineEdit_3.text().strip() or "en"

        # URL của LibreTranslate (có thể override bằng env var)
        url = os.environ.get("LIBRETRANSLATE_URL", "https://libretranslate.com/translate")

        # disable button, show trạng thái
        self.ui.pushButton.setEnabled(False)
        self.ui.lineEdit_4.setText("Đang dịch...")

        # start worker thread
        self.worker = TranslateWorker(text, source, target, url)
        self.worker.finished.connect(self.on_finished)
        self.worker.error.connect(self.on_error)
        self.worker.start()

    def on_finished(self, translated_text):
        self.ui.lineEdit_4.setText(translated_text)
        self.ui.pushButton.setEnabled(True)
        self.worker = None

    def on_error(self, err_msg):
        self.ui.lineEdit_4.setText("Lỗi: " + err_msg)
        self.ui.pushButton.setEnabled(True)
        self.worker = None

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec())
