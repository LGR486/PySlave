import threading
import time
from pymodbus.datastore import ModbusSequentialDataBlock, ModbusServerContext, ModbusSlaveContext
from pymodbus.server.sync import ModbusTcpServer
from pymodbus.server.sync import StartTcpServer


class ModbusTcpSlaveService:
    def __init__(self, host="127.0.0.1", port=1502, register_count=100):
        self.host = host
        self.port = port
        self.register_count = register_count

        # 创建数据区
        self.store = ModbusSlaveContext(
            hr=ModbusSequentialDataBlock(0, [0] * register_count)
        )
        self.context = ModbusServerContext(slaves=self.store, single=True)
        self._server: ModbusTcpServer | None = None
        self._thread: threading.Thread | None = None
        self._running = False

    def start(self):
        if self._running:
            return
        self._running = True

        try:
            self._server = ModbusTcpServer(self.context,address=(self.host,self.port))
            self._thread = threading.Thread(target=self._server.serve_forever,daemon=True)
            self._thread.start();
            print(f"Slave started on {self.host}:{self.port}")
        except Exception as e:
            print("启动失败:",e)
            self._server = None
            self._thread = None
            self._running = False

    def update_register(self, address, value):
        """供外部 UI / 波形线程调用，写入单个寄存器"""
        if 0 <= address < self.register_count:
            self.store.setValues(3, address, [int(value)])

    def stop(self):
        if self._server is None:
            return
        try:
            self._server.shutdown()
            self._server.server_close()
            if self._thread is not None:
                self._thread.join(timeout=2) # 杀死线程
        finally:
            self._server = None
            self._thread = None
            self._running = False
            print("停止")