// Memo Brooch / Evil-Eye Brooch - circuit MVP
// Board: XIAO ESP32S3 Sense (Arduino IDE, esp32 core by Espressif)
// Tools menu: Board "XIAO_ESP32S3", PSRAM "OPI PSRAM"
//
// Press button -> eyelid opens -> LED on, records mic to SD card
// Press again  -> LED off, saves WAV -> eyelid closes
//
// Wiring:
//   Qwiic Button: black GND, red 3V3, blue D4 (SDA), yellow D5 (SCL)
//     (its green light = recording light)
//   Servo signal: D2    Servo red: 5V    Servo brown: GND
//   microSD card (FAT32) in the Sense board slot. Mic is built in.
// Do NOT use D8, D9, D10: the SD card uses them.

#include <ESP_I2S.h>
#include <Wire.h>
#include <SparkFun_Qwiic_Button.h>
#include <FS.h>
#include <SD.h>
#include <WiFi.h>
#include <time.h>

// ---- Optional: real timestamps via phone hotspot. Leave "" to skip. ----
const char* WIFI_SSID = "";
const char* WIFI_PASS = "";
const char* TZ_INFO   = "EST5EDT,M3.2.0,M11.1.0";  // US Eastern

// ---- Pins ----
const int SERVO_PIN = D2;
QwiicButton button;
const int SD_CS     = 21;

// ---- Servo tuning (start small, increase once the lid moves freely) ----
const int CLOSED_DEG = 180;    // reversed: lid closes at 180
const int OPEN_DEG   = 90;     // and opens by turning toward 0 (lower = opens wider)
const int MOVE_MS    = 1000;   // smooth open/close time
const int SERVO_MIN_US = 500;  // pulse at 0 deg
const int SERVO_MAX_US = 2500; // pulse at 180 deg

// ---- Audio ----
const uint32_t SAMPLE_RATE = 16000;
const int GAIN = 4;                       // built-in mic is quiet
const uint32_t MAX_RECORD_MS = 5UL * 60 * 1000;  // safety stop at 5 min

I2SClass i2s;
bool haveClock = false;

// ---------- Servo ----------
void servoDeg(float deg) {
  float us = SERVO_MIN_US + deg * (SERVO_MAX_US - SERVO_MIN_US) / 180.0;
  ledcWrite(SERVO_PIN, (uint32_t)(us * 16383.0 / 20000.0));  // 50 Hz, 14-bit
}

void moveSmooth(int fromDeg, int toDeg, int ms) {
  unsigned long t0 = millis();
  while (true) {
    float u = (millis() - t0) / (float)ms;
    if (u > 1) u = 1;
    float s = u * u * (3 - 2 * u);  // ease in/out
    servoDeg(fromDeg + (toDeg - fromDeg) * s);
    if (u >= 1) break;
    delay(10);
  }
}

// ---------- Button ----------
// Returns true once per press (on the press, not while held).
bool buttonPressed() {
  static bool was = false;
  static unsigned long lastCheck = 0;
  if (millis() - lastCheck < 20) return false;  // don't flood I2C
  lastCheck = millis();
  bool now = button.isPressed();
  bool pressed = now && !was;
  was = now;
  return pressed;
}

void led(bool on) { if (on) button.LEDon(150); else button.LEDoff(); }

// ---------- Errors ----------
void failBlink(const char* msg) {
  Serial.println(msg);
  while (true) {
    led(true); delay(100);
    led(false); delay(100);
  }
}

// ---------- WAV ----------
void put16(uint8_t* p, uint16_t v) { p[0] = v; p[1] = v >> 8; }
void put32(uint8_t* p, uint32_t v) { for (int i = 0; i < 4; i++) p[i] = v >> (8 * i); }

void wavHeader(uint8_t* h, uint32_t dataBytes) {
  memcpy(h, "RIFF", 4);  put32(h + 4, 36 + dataBytes);
  memcpy(h + 8, "WAVEfmt ", 8);
  put32(h + 16, 16); put16(h + 20, 1); put16(h + 22, 1);
  put32(h + 24, SAMPLE_RATE); put32(h + 28, SAMPLE_RATE * 2);
  put16(h + 32, 2); put16(h + 34, 16);
  memcpy(h + 36, "data", 4); put32(h + 40, dataBytes);
}

String nextFileName() {
  char name[40];
  struct tm t;
  if (haveClock && getLocalTime(&t, 100)) {
    strftime(name, sizeof(name), "/%Y-%m-%d_%H-%M-%S.wav", &t);
    return String(name);
  }
  for (int i = 1; i < 10000; i++) {
    snprintf(name, sizeof(name), "/entry_%04d.wav", i);
    if (!SD.exists(name)) break;
  }
  return String(name);
}

// Record until the button is pressed again. Returns bytes of audio written.
uint32_t recordToFile(const String& path) {
  File f = SD.open(path, FILE_WRITE);
  if (!f) { Serial.println("Could not open file"); return 0; }
  uint8_t header[44];
  wavHeader(header, 0);
  f.write(header, 44);

  static int16_t buf[512];
  uint32_t total = 0;
  unsigned long t0 = millis();
  while (millis() - t0 < MAX_RECORD_MS) {
    size_t n = i2s.readBytes((char*)buf, sizeof(buf));
    for (size_t i = 0; i < n / 2; i++) {
      int32_t v = (int32_t)buf[i] * GAIN;
      buf[i] = v > 32767 ? 32767 : (v < -32768 ? -32768 : v);
    }
    f.write((uint8_t*)buf, n);
    total += n;
    if (buttonPressed()) break;
  }
  f.close();

  // Patch the header with the real length.
  f = SD.open(path, "r+");
  if (f) { wavHeader(header, total); f.seek(0); f.write(header, 44); f.close(); }
  return total;
}

void setup() {
  Serial.begin(115200);
  delay(1500);
  Wire.begin();
  if (!button.begin()) {
    Serial.println("Qwiic Button not found. Check its 4 wires.");
    while (true) delay(1000);
  }
  led(false);

  ledcAttach(SERVO_PIN, 50, 14);
  servoDeg(CLOSED_DEG);

  if (!SD.begin(SD_CS)) failBlink("SD card failed. Is a FAT32 card inserted?");

  i2s.setPinsPdmRx(42, 41);  // built-in mic: CLK 42, DATA 41
  if (!i2s.begin(I2S_MODE_PDM_RX, SAMPLE_RATE, I2S_DATA_BIT_WIDTH_16BIT, I2S_SLOT_MODE_MONO))
    failBlink("Mic failed to start");

  if (strlen(WIFI_SSID) > 0) {
    WiFi.begin(WIFI_SSID, WIFI_PASS);
    for (int i = 0; i < 20 && WiFi.status() != WL_CONNECTED; i++) delay(500);
    if (WiFi.status() == WL_CONNECTED) {
      configTzTime(TZ_INFO, "pool.ntp.org");
      struct tm t;
      haveClock = getLocalTime(&t, 5000);
    }
    WiFi.disconnect(true);
    WiFi.mode(WIFI_OFF);
  }
  Serial.println(haveClock ? "Ready (clock set). Press the button." : "Ready. Press the button.");
}

void loop() {
  if (!buttonPressed()) { delay(5); return; }

  Serial.println("Opening...");
  moveSmooth(CLOSED_DEG, OPEN_DEG, MOVE_MS);
  delay(200);  // let it settle so servo noise is not recorded

  String path = nextFileName();
  led(true);
  Serial.println("Recording to " + path + " (press again to stop)");
  uint32_t bytes = recordToFile(path);
  led(false);
  Serial.printf("Saved %.1f s of audio\n", bytes / (SAMPLE_RATE * 2.0));

  // Close smoothly (no blink).
  moveSmooth(OPEN_DEG, CLOSED_DEG, MOVE_MS);
}
