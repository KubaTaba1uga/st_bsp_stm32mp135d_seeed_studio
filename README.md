## Seeed studio STM32MP135D BSP

To build bsp do:
```bash
❯ inv build-bsp
```

The image is build in `build/buildroot/images/sdcard.img`, to flash it onto sdcard being detected as `/dev/sda` do:
```bash
❯ sudo dd bs=4M conv=fsync if=build/buildroot/images/sdcard.img of=/dev/sda status=progress
```

More info about the BSP can be found in docs [here](https://kubataba1uga.github.io/buildroot_bsp_stm32mp135d_seeed_studio/index.html).

### Supported peripherals

| Peripheral  | BSP Support | Notes                                   |
|-------------|-------------|-----------------------------------------|
| RCC         | Yes         | Clock tree initialization               |
| PWR         | Yes         | Power management and low-power modes    |
| SYSCFG      | Yes         | System configuration and pin routing    |
| ETZPC       | Yes         | Peripheral security attribution         |
| TZC         | Yes         | DDR TrustZone controller                |
| BSEC        | Yes         | OTP/fuse access                         |
| DDRCTRL     | Yes         | DDR initialization                      |
| SYSRAM      | Yes         | Boot/runtime memory                     |
| SRAM1/2/3   | Yes         | Internal RAM                            |
| RTC         | Yes         | Real-time clock                         |
| GPIO        | Yes         | LEDs, buttons, expansion header         |
| EXTI        | Yes         | External interrupts                     |
| GIC         | Yes         | Interrupt controller                    |
| USART/UART  | Yes         | Serial console and communication        |
| I2C         | Yes         | PMIC and peripheral control             |
| SPI         | No          | Expansion devices and peripherals       |
| SDMMC1      | Yes         | SD card interface                       |
| SDMMC2      | No          | eMMC interface                          |
| ETH1        | No          | Ethernet port                           |
| ETH2        | No          | Ethernet port                           |
| USB OTG     | Yes         | USB Device/OTG functionality            |
| USBH        | Yes         | USB Host ports                          |
| USBPHYC     | Yes         | USB PHY controller                      |
| IWDG1       | No          | System watchdog                         |
| IWDG2       | No          | Secondary watchdog                      |
| LTDC        | No          | LCD display support                     |
| DCMIPP      | No          | Camera CSI support                      |
| TIM1-17     | No          | PWM, capture, timing                    |
| LPTIM1-5    | No          | Low-power timing                        |
| ADC1        | Yes         | Analog inputs                           |
| ADC2        | No          | Analog inputs/system monitoring         |
| CRYP        | No          | Cryptographic accelerator               |
| HASH        | No          | Hardware hash engine                    |
| RNG         | No          | Hardware random number generator        |
| PKA         | No          | Public key accelerator                  |
| DTS         | No          | Temperature sensor                      |
| MDMA        | No          | High-performance DMA                    |
| DMA1        | No          | DMA engine                              |
| DMA2        | No          | DMA engine                              |
| DMA3        | No          | DMA engine                              |
| DMAMUX1     | No          | DMA request routing                     |
| DMAMUX2     | No          | DMA request routing                     |
| DBGMCU      | Yes         | Debug support                           |
| HDP         | Yes         | Hardware debug port                     |
| DDRPERFM    | No          | DDR performance monitor                 |
| VREFBUF     | No          | Internal analog reference               |
| STGEN       | No          | Mainly used by TF-A/secure world        |
