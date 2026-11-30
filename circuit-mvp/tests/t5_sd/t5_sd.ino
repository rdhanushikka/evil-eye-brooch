// Test 5: microSD card (FAT32) in the slot on the small Sense board.
#include <FS.h>
#include <SD.h>
void setup() {
  Serial.begin(115200);
  delay(2000);
  if (!SD.begin(21)) { Serial.println("FAIL: no SD card found"); return; }
  Serial.printf("OK: card size %llu MB\n", SD.cardSize() / (1024 * 1024));
  File f = SD.open("/test.txt", FILE_WRITE);
  f.println("hello from the brooch");
  f.close();
  f = SD.open("/test.txt");
  Serial.print("Read back: ");
  while (f.available()) Serial.write(f.read());
  f.close();
  Serial.println("SD test done");
}
void loop() {}
