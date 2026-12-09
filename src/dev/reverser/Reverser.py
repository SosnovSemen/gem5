from m5.objects.Device import DmaDevice
from m5.params import *

class Reverser (DmaDevice):
    type = "Reverser"
    cxx_header = "dev/reverser/reverser.hh"
    cxx_class = "gem5::Reverser"

    pio_addr = Param.Addr(0x100000000, "Base MMIO address")
    pio_size = Param.Addr(32, "Size of MMIO region in bytes")
    pio_latency = Param.Latency("10ns", "MMIO access latency")

