// Test 3: button on D1 to GND. LED on D3 lights while held.
void setup() {
  Serial.begin(115200);
  pinMode(D1, INPUT_PULLUP);
  pinMode(D3, OUTPUT);
}
void loop() {
  static int last = HIGH;
  int now = digitalRead(D1);
  digitalWrite(D3, now == LOW ? HIGH : LOW);
  if (now != last) { Serial.println(now == LOW ? "PRESSED" : "released"); last = now; delay(30); }
}
