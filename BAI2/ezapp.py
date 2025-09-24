import sys
from PyQt6 import QtWidgets
from api import Ui_MainWindow
from googletrans import Translator

class MainApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # placeholder cho ô nhập
        self.ui.dich.setPlaceholderText("Enter text to translate")

        # ComboBox source language
        self.ui.nn1.addItems(["auto", "en", "vi", "fr", "es", "ja", "zh-cn"])
        self.ui.nn1.setCurrentIndex(0)

        # ComboBox target language
        self.ui.nn2.addItems(["en", "vi", "fr", "es", "ja", "zh-cn"])
        self.ui.nn2.setCurrentIndex(1)

        # nút dịch
        self.ui.pushButton.clicked.connect(self.translate_text)

        # init Google Translator
        self.translator = Translator()

    def translate_text(self):
        text_to_translate = self.ui.dich.text().strip()
        source_lang = self.ui.nn1.currentText()
        target_lang = self.ui.nn2.currentText()

        try:
            result = self.translator.translate(
                text_to_translate, src=source_lang, dest=target_lang
            )
            self.ui.kq.setText(result.text)
        except Exception as e:
            self.ui.kq.setText(f"Lỗi: {e}")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec())
