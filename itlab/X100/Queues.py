from m5.objects import FUPool
from FUs import ALU0, ALU1, BRU, LSALU, FLU0, FLU1, VLU
#---ПУЛ ФУНКЦИОНАЛЬНЫХ БЛОКОВ ДЛЯ INTEGER QUEUES---#
class IntIssueQueue1FUPool(FUPool):
    FUList = [ALU0()]

class IntIssueQueue0FUPool(FUPool):
    FUList = [ALU1()]

class BranchIssueQueueFUPool(FUPool):
    FUList = [BRU()] 

class LoadStoreIssueQueueFUPool(FUPool):
    FUList = [LSALU()]

class FloatIssueQueue0FUPool(FUPool):
    FUList = [FLU0()]

class FloatIssueQueue1FUPool(FUPool):
    FUList = [FLU1()]

class VectorInstBufferFUPool(FUPool):
    FUList = [VLU()]

