#pragma once
#include "dev/dma_device.hh"
#include "params/Reverser.hh"
#include "sim/eventq.hh"
#include <cstdint>

namespace gem5
{
class Reverser;

class ReadDoneEvent : public Event 
{
  private:
    Reverser *device;
  public:
    ReadDoneEvent(Reverser *dev) : device(dev) {}
    void process() override;
};

class WriteDoneEvent : public Event
{
  private:
    Reverser *device;
  public:
    WriteDoneEvent(Reverser *dev) : device(dev) {}
    void process() override;
};

class Reverser : public DmaDevice
{
  private:
    Addr pioAddr;
    Addr pioSize;
    Tick pioDelay;

    Addr src_reg = 0;       //Адрес начала массива в памяти
    Addr dst_reg = 0;      //Адрес начала ревёрснутого массива
    Addr len_reg = 0;     //Длина массива
    Addr status_reg = 0; //Регистр статуса устройства
    

    uint64_t buffer[2048];

    ReadDoneEvent rd;
    WriteDoneEvent wd;
  public:
    using Params = ReverserParams;
    Reverser(const Params& p);
    AddrRangeList getAddrRanges() const override;
    Tick read(PacketPtr pkt) override;
    Tick write(PacketPtr pkt) override;
    void onReadDone();
    void onWriteDone();
};
}
