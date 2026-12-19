from core.register_model import RegisterItem
from core.tcp_server import ModbusTcpSlaveService

class SlaveViewModel:
    def __init__(self, port=1502):
        self.service = ModbusTcpSlaveService(port=port)
        self.registers = [RegisterItem(i, f"点位{i}", mode="sine") for i in range(10)]
        self.is_running = False

    def start(self):
        if not self.is_running:
            self.service.start()
            self.is_running = True

    def stop(self):
        if self.is_running:
            self.service.stop()
            self.is_running = False

    def tick(self, t):
        """UI 定时器每 500ms 调用一次，计算新值并推给 TCP 层"""
        for item in self.registers:
            val = item.update_value(t)
            self.service.update_register(item.address, val)