from m5.objects import FUDesc, OpDesc
#---КАСТОМНЫЕ ФУНКЦИОНАЛЬНЫЕ БЛОКИ---#
#Значения opLat и pipelined взяты из RISCVSchedSpacemitX100.td llvm
class BRU(FUDesc):
    #BRU
    opList = [OpDesc(opClass = "IntAlu", opLat = 2)] #Допущение, операции, исполняемые IntALU, могут попасть в очередь ветвлений
    count = 1

class ALU0(FUDesc):
    #MISC, DIV
    opList = [
        OpDesc(opClass="IntAlu", opLat=1, pipelined=True),
        OpDesc(opClass="IntDiv", opLat=22, pipelined=False)
    ]
    count = 1

class ALU1(FUDesc):
    #MULT
    opList = [
        OpDesc(opClass="IntMult", opLat=3, pipelined=True),
    ]
    count = 1

class LSALU(FUDesc): 
    opList = [
        OpDesc(opClass="MemRead"),
        OpDesc(opClass="MemWrite"),
        OpDesc(opClass="SimdUnitStrideLoad"),
        OpDesc(opClass="SimdUnitStrideStore"),
        OpDesc(opClass="SimdUnitStrideMaskLoad"),
        OpDesc(opClass="SimdUnitStrideMaskStore"),
        OpDesc(opClass="SimdStridedLoad"),
        OpDesc(opClass="SimdStridedStore"),
        OpDesc(opClass="SimdIndexedLoad"),
        OpDesc(opClass="SimdIndexedStore"),
        OpDesc(opClass="SimdWholeRegisterLoad"),
        OpDesc(opClass="SimdWholeRegisterStore"),
        OpDesc(opClass="SimdUnitStrideFaultOnlyFirstLoad"),
        OpDesc(opClass="SimdUnitStrideSegmentedLoad"),
        OpDesc(opClass="SimdUnitStrideSegmentedStore"),
        OpDesc(opClass="SimdUnitStrideSegmentedFaultOnlyFirstLoad"),
        OpDesc(opClass="SimdStrideSegmentedLoad"),
        OpDesc(opClass="SimdStrideSegmentedStore")
    ]
    count = 2

class FLU0(FUDesc):
    #FAU, FMA, FCVT
    opList = [
        OpDesc(opClass="FloatAdd", opLat=3, pipelined=True),
        OpDesc(opClass="FloatCmp", opLat=3, pipelined=True),
        OpDesc(opClass="FloatMult", opLat=4, pipelined=True),
        OpDesc(opClass="FloatMultAcc", opLat=4, pipelined=True),
        OpDesc(opClass="FloatCvt", opLat=3, pipelined=True),
        OpDesc(opClass="Bf16Cvt", opLat=3, pipelined=True),
        OpDesc(opClass="FloatMemWrite"),
        OpDesc(opClass="FloatMemRead")
    ]
    count = 1

class FLU1(FUDesc):
    #FAU, FMA, FDIV
    opList = [
        OpDesc(opClass="FloatAdd", opLat=3, pipelined=True),
        OpDesc(opClass="FloatCmp", opLat=3, pipelined=True),
        OpDesc(opClass="FloatMult", opLat=4, pipelined=True),
        OpDesc(opClass="FloatMultAcc", opLat=4, pipelined=True),
        OpDesc(opClass="FloatDiv", opLat=20, pipelined=False),
        OpDesc(opClass="FloatSqrt", opLat=20, pipelined=False)
    ]
    count = 1

class VLU(FUDesc):
    opList = [
        OpDesc(opClass="SimdAdd"),
        OpDesc(opClass="SimdAddAcc"),
        OpDesc(opClass="SimdAlu"),
        OpDesc(opClass="SimdCmp"),
        OpDesc(opClass="SimdCvt"),
        OpDesc(opClass="SimdMisc"),
        OpDesc(opClass="SimdMult"),
        OpDesc(opClass="SimdMultAcc"),
        OpDesc(opClass="SimdMatMultAcc"),
        OpDesc(opClass="SimdShift"),
        OpDesc(opClass="SimdShiftAcc"),
        OpDesc(opClass="SimdDiv"),
        OpDesc(opClass="SimdSqrt"),
        OpDesc(opClass="SimdFloatAdd"),
        OpDesc(opClass="SimdFloatAlu"),
        OpDesc(opClass="SimdFloatCmp"),
        OpDesc(opClass="SimdFloatCvt"),
        OpDesc(opClass="SimdFloatDiv"),
        OpDesc(opClass="SimdFloatMisc"),
        OpDesc(opClass="SimdFloatMult"),
        OpDesc(opClass="SimdFloatMultAcc"),
        OpDesc(opClass="SimdFloatMatMultAcc"),
        OpDesc(opClass="SimdFloatSqrt"),
        OpDesc(opClass="SimdReduceAdd"),
        OpDesc(opClass="SimdReduceAlu"),
        OpDesc(opClass="SimdReduceCmp"),
        OpDesc(opClass="SimdFloatReduceAdd"),
        OpDesc(opClass="SimdFloatReduceCmp"),
        OpDesc(opClass="SimdExt"),
        OpDesc(opClass="SimdFloatExt"),
        OpDesc(opClass="SimdConfig"),
        OpDesc(opClass="SimdDotProd"),
        OpDesc(opClass="SimdAes"),
        OpDesc(opClass="SimdAesMix"),
        OpDesc(opClass="SimdSha1Hash"),
        OpDesc(opClass="SimdSha1Hash2"),
        OpDesc(opClass="SimdSha256Hash"),
        OpDesc(opClass="SimdSha256Hash2"),
        OpDesc(opClass="SimdShaSigma2"),
        OpDesc(opClass="SimdShaSigma3"),
        OpDesc(opClass="SimdSha3"),
        OpDesc(opClass="SimdSm4e"),
        OpDesc(opClass="SimdCrc"),
        OpDesc(opClass="SimdBf16Add"),
        OpDesc(opClass="SimdBf16Cmp"),
        OpDesc(opClass="SimdBf16Cvt"),
        OpDesc(opClass="SimdBf16DotProd"),
        OpDesc(opClass="SimdBf16MatMultAcc"),
        OpDesc(opClass="SimdBf16Mult"),
        OpDesc(opClass="SimdBf16MultAcc"),
    ]
    count = 1

