from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem, QComboBox)
from PyQt5.QtCore import QTimer
from ui.view_model import SlaveViewModel

from core.register_model import (MODE_MAP,MODE_REVERSE_MAP)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Modbus TCP Slave 仿真器")
        self.resize(800, 500)

        self.vm = SlaveViewModel(port=1502)
        self.t = 0.0

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # 顶部
        top = QHBoxLayout()
        top.addWidget(QLabel("端口:"))
        self.port_edit = QLineEdit("502") # 别动502 能跑TCP连接
        top.addWidget(self.port_edit)

        self.btn_start = QPushButton("启动从站")
        self.btn_start.clicked.connect(self.on_start)
        top.addWidget(self.btn_start)

        self.btn_stop = QPushButton("停止从站")
        self.btn_stop.clicked.connect(self.on_stop)
        top.addWidget(self.btn_stop)
        self.btn_stop.setEnabled(False)

        layout.addLayout(top)

        # 表格
        self.table = QTableWidget(10, 4)
        self.table.setHorizontalHeaderLabels(["地址", "名称", "当前值", "波形模式"])
        for row in range(10):
            self.table.setItem(row, 0, QTableWidgetItem(str(row)))
            self.table.setItem(row, 1, QTableWidgetItem(f"点位{row}"))
            self.table.setItem(row, 2, QTableWidgetItem("0"))

            combo = QComboBox()
            combo.addItems(list(MODE_MAP.keys()))
            current_en = self.vm.registers[row].mode  # "sine"
            combo.setCurrentText(MODE_REVERSE_MAP.get(current_en, "正弦波"))
            combo.currentTextChanged.connect(
                lambda cn_text, r=row: self.on_mode_changed(r, MODE_MAP.get(cn_text, "sine"))
            )
            self.table.setCellWidget(row, 3, combo)

        layout.addWidget(self.table)

        # UI 定时器驱动 VM tick
        self.timer = QTimer()
        self.timer.timeout.connect(self.on_tick)

    def on_start(self):
        self.vm.service.port = int(self.port_edit.text())
        self.vm.start()
        self.timer.start(500)  # 每 500ms 更新一次波形
        self.btn_start.setEnabled(False)
        self.btn_stop.setEnabled(True)

    def on_stop(self):
        self.timer.stop()
        self.vm.stop()
        self.btn_start.setEnabled(True)
        self.btn_stop.setEnabled(False)

    def on_tick(self):
        self.t += 0.2
        self.vm.tick(self.t)
        # 刷新 UI 表格
        for row, item in enumerate(self.vm.registers):
            self.table.setItem(row, 2, QTableWidgetItem(str(item.current_value)))

    def on_mode_changed(self, row, mode_en):
        self.vm.registers[row].mode = mode_en
        print("mode changed:", row, mode_en)


    def closeEvent(self, event):
        self.timer.stop()
        self.vm.stop()
        event.accept()