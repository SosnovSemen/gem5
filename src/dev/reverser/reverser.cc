#include "mem/packet_access.hh"
#include <cstdint>
#include "dev/reverser/reverser.hh"
#include "debug/Reverser.hh"
#include "base/trace.hh"

namespace gem5
{

//Классы событий
void ReadDoneEvent::process() { device->onReadDone(); }
void WriteDoneEvent::process() { device->onWriteDone(); }

//Ревёрсер
Reverser::Reverser(const Params& p) : DmaDevice(p), pioAddr(p.pio_addr), pioSize(p.pio_size), pioDelay(p.pio_latency), rd(this), wd(this) {}

AddrRangeList Reverser::getAddrRanges() const { return { RangeSize(pioAddr, pioSize) }; } //Автоматическое конструирование списка

Tick Reverser::read(PacketPtr pkt)
{
  Addr offset = pkt->getAddr() - pioAddr;
  uint64_t val = 0;
  switch (offset) 
  {
    case 0x00: val = src_reg; break;
    case 0x08: val = dst_reg; break;
    case 0x10: val = len_reg; break;
    case 0x18: val = status_reg; break;
  }
  pkt->setLE<uint64_t>(val);
  pkt->makeAtomicResponse();
  return pioDelay;
}

Tick Reverser::write(PacketPtr pkt)
{
  Addr offset = pkt->getAddr() - pioAddr;
  uint64_t val = pkt->getLE<uint64_t>();

  DPRINTF(Reverser, "WRITE addr=%#x offset=%#x size=%u val=%#lx\n", pkt->getAddr(), offset, pkt->getSize(), val);

  switch (offset)
  {
    case 0x00: src_reg = val; break;
    case 0x08: dst_reg = val; break;
    case 0x10: len_reg = val; break;
    case 0x18:
    {
      status_reg = val;
      if (val == 1)
      {
        dmaRead(src_reg, len_reg*sizeof(uint64_t), &rd, (uint8_t*)buffer); 
      }
      break;
    }
  }
  pkt->makeAtomicResponse();
  return pioDelay;
}
//Когда события произойдут
void Reverser::onReadDone()
{
  DPRINTF(Reverser, "onReadDone: starting dmaWrite to %#x\n", dst_reg);

  for (uint64_t i = 0; i < len_reg/2; i++)
  {
    uint64_t tmp = buffer[i];
    buffer[i] = buffer[len_reg - 1 - i];
    buffer[len_reg - 1 - i] = tmp;
  }
  dmaWrite(dst_reg, len_reg*sizeof(uint64_t), &wd, (uint8_t*)buffer);
}
void Reverser::onWriteDone() 
{
  DPRINTF(Reverser, "onWriteDone: resetting status_reg\n");

  status_reg = 0;
}
}



