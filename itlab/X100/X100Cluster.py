from m5.objects import Cache, L2XBar, AddrRange, IOXBar
from X100Core import X100Core

#---КЛАСС КЛАСТЕРА X100---#
class X100Cluster:
    # Конструктор
    def __init__(self, num_cores=4):
        self.cores = [X100Core() for i in range(num_cores)]
        self.l1i_caches = [
            Cache(size="64KiB", 
            assoc=4,
            tag_latency=2,
            data_latency=2,
            response_latency=2,
            mshrs=16,
            tgts_per_mshr=8)
            for i in range(num_cores)
        ]
        # L1D кэширует только основную ОЗУ (0..4GiB), пропуская MMIO мимо
        self.l1d_caches = [
            Cache(size="64KiB",
            assoc=4,
            tag_latency=2,
            data_latency=2, 
            response_latency=2, 
            mshrs=16,
            tgts_per_mshr=8,
            addr_ranges=[AddrRange('4GiB')])
            for i in range(num_cores)
        ]
        # Шины перед L1D для отвода некэшируемого MMIO-трафика в обход кэшей
        self.mmio_buses = [IOXBar() for i in range(num_cores)]

        self.l2_cache = Cache(
            size="4MiB",
            assoc=16, 
            tag_latency=20, 
            data_latency=20,
            response_latency=20, 
            mshrs=32, 
            tgts_per_mshr=12,
            addr_ranges=[AddrRange('4GiB')]
        )
        self.l2_bus = L2XBar()

    # Метод соединения портов внутри кластера
    def connect_ports(self):
        for i in range(len(self.cores)):
            self.cores[i].icache_port = self.l1i_caches[i].cpu_side
            # Порт данных ядра идёт в разветвитель mmio_bus
            self.cores[i].dcache_port = self.mmio_buses[i].cpu_side_ports
            # Всё, что попадает в 0..4GiB, идёт дальше в L1D кэш
            self.l1d_caches[i].cpu_side = self.mmio_buses[i].mem_side_ports

        for l1i in self.l1i_caches:
            l1i.mem_side = self.l2_bus.cpu_side_ports
        for l1d in self.l1d_caches:
            l1d.mem_side = self.l2_bus.cpu_side_ports

        self.l2_cache.cpu_side = self.l2_bus.mem_side_ports

