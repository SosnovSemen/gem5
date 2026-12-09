#include <stdint.h>
#include <sys/types.h>
#include <stdio.h>

int main(void)
{
  /*Указатели на MMIO-регистры*/
  volatile uint64_t* src_reg = (volatile uint64_t*)(0x100000000ULL + 0x00);
  volatile uint64_t* dst_reg = (volatile uint64_t*)(0x100000000ULL + 0x08);
  volatile uint64_t* len_reg = (volatile uint64_t*)(0x100000000ULL + 0x10);
  volatile uint64_t* status_reg = (volatile uint64_t*)(0x100000000ULL + 0x18);
  volatile uint64_t* src = (volatile uint64_t*)(0x80000000ULL);  //адрес исходного массива в памяти
  volatile uint64_t* dst = (volatile uint64_t*)(0x80004000ULL); //адрес ревёрснутого массива в памяти
  
  /*Массив для параллельных вычислений*/
  uint64_t work_arr[1024];

  /*Заполнение случайными элементами*/
  for (unsigned int i = 0; i < 1024u; i++)
  {
    work_arr[i] = i * 7ULL + 3ULL; //Имитация случайных чисел
    src[i] = i * 2ULL + 5ULL; 
  }

  /*Заполнение регистров MMIO и указание акселератору*/
  *src_reg = (uint64_t)src;
  *dst_reg = (uint64_t)dst;
  *len_reg = 1024ULL; 
  *status_reg = 1ULL;

  /*Параллельная работа*/
  uint64_t sum = 0;
  for (unsigned int i = 0; i < 1024u; i++)
  {
    sum+= work_arr[i];
  }

  while (*status_reg != 0) {} //Ждём, пока акселератор закончит работу
  
  printf("Sum: %lu | src[0] = %lu | dst[1023] = %lu\n", sum, src[0], dst[1023]); //Должны быть равны

  return 0;
}
