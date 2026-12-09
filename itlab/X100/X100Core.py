from m5.objects import RiscvO3CPU, IQUnit, BranchPredictor, TAGE, SimpleBTB, ReturnAddrStack, RiscvISA
from Queues import *
#---ЯДРО X100---#
class X100Core(RiscvO3CPU):
    fetchWidth = 4 #допущение чтобы не было простоев
    fetchBufferSize = 64
    fetchQueueSize = 32 #Instruction Buffer из Figure 2
    decodeWidth = 4 #Decode & Split 4 way из Figure 2
    renameWidth = 4 #допущение чтобы не было простоев 
    dispatchWidth = 4 #4-wide dispatch из документации
    issueWidth = 4 #допущение чтобы не было простоев
    wbWidth = 4 #допущение чтобы не было простоев
    commitWidth = 4 #допущение чтобы не было простоев
    LQEntries = 32 #допущение, оставлены значения по умолчанию
    SQEntries = 32 #допущение, оставлены значения по умолчанию
    numRobs = 1 #ROB из Figure 2
    numPhysIntRegs = 96 #Int Physical Register File из Figure 2
    numPhysFloatRegs = 64 #Float Physical Register File
    numPhysVecRegs = 256 
    instQueues = [ 
        IQUnit(numEntries = 12, fuPool = IntIssueQueue1FUPool()),
        IQUnit(numEntries = 12, fuPool = IntIssueQueue0FUPool()),
        IQUnit(numEntries = 12, fuPool = BranchIssueQueueFUPool()),
        IQUnit(numEntries = 28, fuPool = LoadStoreIssueQueueFUPool()), #Допущение, в X100 есть отдельная очередь StoreDataIssue на 12 входов, здесь она слита с Load/Store очередью
        IQUnit(numEntries = 8, fuPool = FloatIssueQueue0FUPool()),
        IQUnit(numEntries = 8, fuPool = FloatIssueQueue1FUPool()),
        IQUnit(numEntries = 64, fuPool = VectorInstBufferFUPool())
    ]
    numROBEntries = 64 #Сжатия записей нет, из-за чего ROB будет заполнятся быстрее чем в оригинальной модели
    smtNumFetchingThreads = 1
    branchPred = BranchPredictor(conditionalBranchPred=TAGE()) #В Х100 используется TAGE
    isa = RiscvISA(enable_rvv=True, vlen=256, elen=64)





 
