	





													 Raspberry Pi 2×20 Header

                                                         ┌──────┬──────┐
								   3V3        (3V3)      │  1   │  2   │      (5V)        5V
								   GPIO2      (PE8)      │  3   │  4   │      (5V)        5V
           TIM16_CH1 (AF1)   --	   GPIO3      (PB8)      │  5   │  6   │      (GND)       GND
		   TIM3_CH4 (AF2)	 --	   GPIO4      (PB1)      │  7   │  8   │      (PF13)      GPIO14
								   GND        (GND)      │  9   │ 10   │      (PD15)      GPIO15
								   GPIO17     (PD4)      │ 11   │ 12   │      (PC0)       GPIO18
	       TIM4_CH2 (AF2)	 --	   GPIO27     (PD13)     │ 13   │ 14   │      (GND)       GND
								   GPIO22     (PF10)     │ 15   │ 16   │      (PE14)      GPIO23
								   3V3        (3V3)      │ 17   │ 18   │      (PD5)       GPIO24
								   GPIO10     (PH12)     │ 19   │ 20   │      (GND)       GND
								   GPIO9      (PE4)      │ 21   │ 22   │      (PF9)       GPIO25   --  TIM14_CH1 (AF7)
								   GPIO11     (PG10)     │ 23   │ 24   │      (PH11)      GPIO8    --  TIM5_CH2 (AF1)
								   GND        (GND)      │ 25   │ 26   │      (PE10)      GPIO7
								   ID_SD      (PD7)      │ 27   │ 28   │      (PH3)       ID_SC
								   GPIO5      (PB10)     │ 29   │ 30   │      (GND)       GND
								   GPIO6      (PA7)      │ 31   │ 32   │      (PA3)       GPIO12   -- TIM15_CH2 (AF4)
           TIM13_CH1 (AF8)	 --	   GPIO13     (PA6)      │ 33   │ 34   │      (GND)       GND
		   TIM1_CH2	(AF1)	 --	   GPIO19     (PE11)     │ 35   │ 36   │      (PD3)       GPIO16
								   GPIO26     (PD11)     │ 37   │ 38   │      (PA5)       GPIO20   -- TIM2_CH1 (AF1)
								   GND        (GND) 	 │ 39   │ 40   │      (PA0)       GPIO21   -- TIM5_CH1 (AF1)
														 └──────┴──────┘


Raspberry Pi GPIO  ->  STM32 GPIO

GPIO2   -> PE8  -> TIM1_CH1N (AF1)
GPIO3   -> PB8  -> TIM16_CH1 (AF1), TIM4_CH3 (AF2)
GPIO4   -> PB1  -> TIM1_CH3N (AF1), TIM3_CH4 (AF2), TIM8_CH3N (AF3)
GPIO14  -> PF13 -> --
GPIO15  -> PD15 -> TIM4_CH4 (AF2)
GPIO17  -> PD4  -> --
GPIO18  -> PC0  -> --
GPIO27  -> PD13 -> TIM4_CH2 (AF2)
GPIO22  -> PF10 -> --
GPIO23  -> PE14 -> --
GPIO24  -> PD5  -> --
GPIO10  -> PH12 -> TIM5_CH3 (AF2)
GPIO9   -> PE4  -> TIM15_CH1N (AF4)
GPIO25  -> PF9  -> TIM17_CH1N (AF1), TIM1_CH1 (AF2), TIM14_CH1 (AF7)
GPIO11  -> PG10 -> --
GPIO8   -> PH11 -> TIM5_CH2 (AF1)
GPIO7   -> PE10 -> TIM1_CH2N (AF1)
GPIO5   -> PB10 -> TIM2_CH3 (AF1)
GPIO6   -> PA7  -> TIM1_CH1N (AF1), TIM3_CH2 (AF2), TIM8_CH1N (AF3), TIM14_CH1 (AF7)
GPIO12  -> PA3  -> TIM2_CH4 (AF1), TIM5_CH4 (AF2), TIM15_CH2 (AF4)
GPIO13  -> PA6  -> TIM3_CH1 (AF2), TIM13_CH1 (AF8)
GPIO16  -> PD3  -> ---
GPIO19  -> PE11 -> TIM1_CH2 (AF1)
GPIO20  -> PA5  -> TIM2_CH1 (AF1), TIM8_CH1N (AF3)
GPIO26  -> PD11 -> --
GPIO21  -> PA0  -> TIM2_CH1 (AF1), TIM5_CH1 (AF2)


Raspberry Pi GPIO  ->  STM32 GPIO

GPIO2   -> PE8  -> --
GPIO3   -> PB8  -> TIM16_CH1 (AF1)
GPIO4   -> PB1  -> TIM3_CH4 (AF2)
GPIO14  -> PF13 -> --
GPIO15  -> PD15 -> --
GPIO17  -> PD4  -> --
GPIO18  -> PC0  -> --
GPIO27  -> PD13 -> TIM4_CH2 (AF2)
GPIO22  -> PF10 -> --
GPIO23  -> PE14 -> --
GPIO24  -> PD5  -> --
GPIO10  -> PH12 -> --
GPIO9   -> PE4  -> --
GPIO25  -> PF9  -> TIM14_CH1 (AF7)
GPIO11  -> PG10 -> --
GPIO8   -> PH11 -> TIM5_CH2 (AF1)
GPIO7   -> PE10 -> --
GPIO5   -> PB10 -> --
GPIO6   -> PA7  -> --
GPIO12  -> PA3  -> TIM15_CH2 (AF4)
GPIO13  -> PA6  -> TIM13_CH1 (AF8)
GPIO16  -> PD3  -> ---
GPIO19  -> PE11 -> TIM1_CH2 (AF1)
GPIO20  -> PA5  -> TIM8_CH1N (AF3)
GPIO26  -> PD11 -> --
GPIO21  -> PA0  -> TIM2_CH1 (AF1)

