from PySide2.QtWidgets import QApplication, QMessageBox, QFileDialog
from PySide2.QtUiTools import QUiLoader

class MainWindow:

    def __init__(self):
        # 从文件中加载UI定义

        # 从 UI 定义中动态 创建一个相应的窗口对象
        # 注意：里面的控件对象也成为窗口对象的属性了
        # 比如 self.ui.button , self.ui.textEdit
        self.ui = QUiLoader().load('ui/procurementaudit.ui')

        self.ui.button.clicked.connect(self.browse_file)

    def browse_file(self):
        # 打开文件选择对话框
        # dir_path = QFileDialog.getExistingDirectory(self, "选择目录")
        # 示例：显式传递所有参数（含默认值）  
        # dir_path = QFileDialog.getExistingDirectory(None, '选择目录', '', ) 
        dir_path = str(QFileDialog.getOpenFileName (None, '选择文件','',)[0])
        print (dir_path)
        if dir_path:
            self.ui.lineEdit_filePath.setText(dir_path)

# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     window = MainWindow()
#     window.show()
#     sys.exit(app.exec_())

app = QApplication([])
Window = MainWindow()
Window.ui.show()
app.exec_()