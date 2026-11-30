// Test 1: board only. Tiny orange LED on the XIAO blinks, Serial prints.
void setup() {
  Serial.begin(115200);
  pinMode(LED_BUILTIN, OUTPUT);
}
void loop() {
  digitalWrite(LED_BUILTIN, LOW);  delay(500);   // LOW = on for this LED
  digitalWrite(LED_BUILTIN, HIGH); delay(500);
  Serial.println("Board alive");
}
