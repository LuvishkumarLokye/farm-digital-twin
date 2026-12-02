   ## Electrical Safety Rules
   - ESP32 GPIO pins are 3.3V logic. Never connect a 5V sensor output directly to an ESP32 GPIO pin.
   - DHT22 will be powered by 3.3V or 5V (check breakout board), but data line must be 3.3V safe.
   - YL-100 Analog Output (AO) will be read via an ADC pin (e.g., GPIO 34, 35, 36, or 39, which are input-only and safer).