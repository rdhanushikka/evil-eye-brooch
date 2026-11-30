// Test 6: built-in mic. Prints a loudness bar. Talk or clap: the bar should jump.
#include <ESP_I2S.h>
I2SClass i2s;
void setup() {
  Serial.begin(115200);
  delay(2000);
  i2s.setPinsPdmRx(42, 41);
  if (!i2s.begin(I2S_MODE_PDM_RX, 16000, I2S_DATA_BIT_WIDTH_16BIT, I2S_SLOT_MODE_MONO)) {
    Serial.println("FAIL: mic did not start");
    while (true) delay(1000);
  }
  Serial.println("Mic OK. Talk now.");
}
void loop() {
  static int16_t buf[1600];  // 0.1 s
  size_t n = i2s.readBytes((char*)buf, sizeof(buf)) / 2;
  int peak = 0;
  for (size_t i = 0; i < n; i++) peak = max(peak, abs((int)buf[i]));
  int bars = peak / 200;
  if (bars > 60) bars = 60;
  for (int i = 0; i < bars; i++) Serial.print('#');
  Serial.println();
}
