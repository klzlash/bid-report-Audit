"""
政府采购审计系统 - PySide6 GUI 入口
用于加载 Vue Web 应用
"""
import sys
import webbrowser
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget, QLabel
from PySide6.QtCore import QTimer, Qt


def open_vue_app():
    """在默认浏览器中打开 Vue 应用"""
    url = "http://localhost:5173"
    print(f"正在打开 Vue 应用: {url}")
    webbrowser.open(url)


def main():
    app = QApplication(sys.argv)

    window = QMainWindow()
    window.resize(600, 400)
    window.move(300, 310)
    window.setWindowTitle('政府采购审计系统')

    # 创建中心部件
    central_widget = QWidget()
    layout = QVBoxLayout()

    # 添加标题
    title_label = QLabel('政府采购审计系统')
    title_label.setStyleSheet('font-size: 24px; font-weight: bold; padding: 20px;')
    title_label.setAlignment(Qt.AlignCenter)

    # 添加说明文字
    desc_label = QLabel('点击下方按钮启动 Web 应用')
    desc_label.setStyleSheet('font-size: 14px; padding: 10px;')
    desc_label.setAlignment(Qt.AlignCenter)

    # 添加启动按钮
    open_btn = QPushButton('启动 Web 应用')
    open_btn.setStyleSheet('''
        QPushButton {
            background-color: #1890ff;
            color: white;
            border: none;
            padding: 12px 24px;
            font-size: 16px;
            border-radius: 4px;
        }
        QPushButton:hover {
            background-color: #40a9ff;
        }
    ''')
    open_btn.clicked.connect(open_vue_app)

    # 添加退出按钮
    exit_btn = QPushButton('退出')
    exit_btn.setStyleSheet('''
        QPushButton {
            background-color: #f0f0f0;
            border: 1px solid #d9d9d9;
            padding: 12px 24px;
            font-size: 16px;
            border-radius: 4px;
        }
        QPushButton:hover {
            background-color: #d9d9d9;
        }
    ''')
    exit_btn.clicked.connect(app.quit)

    layout.addWidget(title_label)
    layout.addWidget(desc_label)
    layout.addWidget(open_btn)
    layout.addWidget(exit_btn)

    central_widget.setLayout(layout)
    window.setCentralWidget(central_widget)

    window.show()

    # 启动时自动打开浏览器
    QTimer.singleShot(500, open_vue_app)

    sys.exit(app.exec())


if __name__ == '__main__':
    main()
