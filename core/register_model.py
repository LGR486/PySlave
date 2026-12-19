import math
import random

MODE_MAP = {
    "正弦波": "sine",
    "随机噪声": "random",
    "阶跃": "step",
    "固定值": "static"
}
MODE_REVERSE_MAP = {v: k for k, v in MODE_MAP.items()}

class RegisterItem:
    def __init__(self, address, name, mode="sine", base=50, amplitude=30, noise=5):
        self.address = address
        self.name = name
        self.mode = mode  # sine, random, step, static
        self.base = base
        self.amplitude = amplitude
        self.noise = noise
        self.current_value = 0

    def update_value(self, t):
        if self.mode == "sine":
            val = self.base + self.amplitude * math.sin(t)
        elif self.mode == "random":
            val = self.base + random.randint(-self.noise, self.noise)
        elif self.mode == "step":
            val = self.base if int(t) % 2 == 0 else self.base + self.amplitude
        else:
            val = self.base

        # 模拟噪声
        # val += random.randint(-self.noise, self.noise)
        self.current_value = max(0, int(val))
        return self.current_value