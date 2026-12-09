import m5
from m5.objects import System, SystemXBar, MemCtrl, DDR4_2400_8x8, Root, SrcClockDomain, VoltageDomain, AddrRange, SEWorkload, Process, SubSystem, Reverser, NULL
from X100Cluster import X100Cluster

# Система
system = System()
system.clk_domain = SrcClockDomain()
system.clk_domain.clock = '2.4GHz'
system.clk_domain.voltage_domain = VoltageDomain()
system.mem_mode = 'timing'
system.mem_ranges = [AddrRange('4GiB')]

# Настройка кластера (1 ядро)
cluster_a = X100Cluster(num_cores=1)
cluster_a.connect_ports()

# Подключение кластера как подсистемы
sys_a = SubSystem()
sys_a.cpu = cluster_a.cores
sys_a.l1i = cluster_a.l1i_caches
sys_a.l1d = cluster_a.l1d_caches
sys_a.l2 = cluster_a.l2_cache
sys_a.l2bus = cluster_a.l2_bus
sys_a.mmiobus = cluster_a.mmio_buses
system.cluster_a = sys_a

# Соединение L2 кэша и обходного пути MMIO с общей шиной
system.membus = SystemXBar(snoop_filter=NULL)
cluster_a.l2_cache.mem_side = system.membus.cpu_side_ports
for mbus in cluster_a.mmio_buses:
    mbus.default = system.membus.cpu_side_ports

# Оперативная память
system.mem_ctrl = MemCtrl()
system.mem_ctrl.dram = DDR4_2400_8x8()
system.mem_ctrl.dram.range = system.mem_ranges[0]
system.mem_ctrl.port = system.membus.mem_side_ports

# Акселератор
system.reverser = Reverser(pio_addr=0x100000000, pio_size=64, pio_latency="10ns")
system.reverser.pio = system.membus.mem_side_ports
system.reverser.dma = system.membus.cpu_side_ports

binary_path = './itlab/programs/reverser_test.riscv'
system.workload = SEWorkload.init_compatible(binary_path)

process = Process()
process.cmd = [binary_path]

# Присваивание процесса ядру
for core in sys_a.cpu:
    core.createInterruptController()
    core.workload = process
    core.createThreads()

root = Root(full_system=False, system=system)
m5.instantiate()

# Маппинг виртуальных адресов в физические
process.map(vaddr=0x100000000, paddr=0x100000000, size=0x1000, cacheable=False)
process.map(vaddr=0x80000000, paddr=0x80000000, size=0x8000, cacheable=False)

print("Beginning simulation!")
exit_event = m5.simulate(500000000)
print(f'Exiting @ tick {m5.curTick()} because {exit_event.getCause()}')

