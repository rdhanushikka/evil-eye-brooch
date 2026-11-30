// Servo jog tool: move the servo 10 degrees at a time to fit the lid.
//
// Two ways to control it (use either):
//  1) Qwiic Joystick (chain it to the Qwiic Button's 2nd plug with a Qwiic cable):
//       push RIGHT = +10 deg, push LEFT = -10 deg (let it spring back between steps)
//  2) Serial Monitor (115200): type  d  or  +  then Enter = +10 deg
//                                    a  or  -  then Enter = -10 deg
//                                    a number like 135 then Enter = go to that angle
// The current angle prints after every move.
// To go back to the brooch: open brooch_mvp_qwiic and upload it.
#include <Wire.h>
#include <SparkFun_Qwiic_Joystick_Arduino_Library.h>

JOYSTICK joystick;
bool haveJoystick = false;
const int STEP = 10;
int angle = 180;  // start at the brooch's "closed" position

void servoDeg(float deg) {
  float us = 500 + deg * 2000.0 / 180.0;
  ledcWrite(D2, (uint32_t)(us * 16383.0 / 20000.0));
}

void moveTo(int a) {
  angle = constrain(a, 0, 180);
  servoDeg(angle);
  Serial.printf("Servo angle: %d\n", angle);
}

void setup() {
  Serial.begin(115200);
  delay(1500);
  ledcAttach(D2, 50, 14);
  Wire.begin();
  haveJoystick = joystick.begin();
  Serial.println(haveJoystick ? "Joystick found: push left/right to move."
                              : "No joystick. Use Serial Monitor: d/+ = +10, a/- = -10, or type an angle.");
  moveTo(angle);
}

void loop() {
  // Serial keys
  if (Serial.available()) {
    String s = Serial.readStringUntil('\n');
    s.trim();
    if (s == "d" || s == "+") moveTo(angle + STEP);
    else if (s == "a" || s == "-") moveTo(angle - STEP);
    else if (s.length() > 0 && isDigit(s[0])) moveTo(s.toInt());
  }

  // Joystick: one step per push, must return to center before the next
  if (haveJoystick) {
    static bool centered = true;
    int h = joystick.getHorizontal();  // 0..1023, center ~512
    if (centered && h > 850) { moveTo(angle + STEP); centered = false; }
    else if (centered && h < 170) { moveTo(angle - STEP); centered = false; }
    else if (h > 400 && h < 624) centered = true;
  }
  delay(20);
}
