import struct
import time

from smbus2 import SMBus

I2C_BUS = 1
ADDR = 0x26
REG_WEIGHT = 0x10  # float32 LE, gramy
REG_TARE = 0x50


class Scale:
    """M5Stack U177 Mini Scales po I2C."""

    def __init__(self, bus=I2C_BUS, addr=ADDR):
        self.bus = SMBus(bus)
        self.addr = addr

    def read(self):
        raw = self.bus.read_i2c_block_data(self.addr, REG_WEIGHT, 4)
        return struct.unpack("<f", bytes(raw))[0]

    def tare(self):
        self.bus.write_byte_data(self.addr, REG_TARE, 1)
        time.sleep(0.5)


if __name__ == "__main__":
    scale = Scale()
    try:
        while True:
            print(f"{scale.read():8.1f} g")
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass
