// Servo web controller: the XIAO makes its own Wi-Fi and serves a control page.
//  1) Upload this sketch.
//  2) On your phone or laptop, join Wi-Fi "Brooch-Servo" (password: brooch123).
//  3) Open http://192.168.4.1 in a browser.
//  Big Center (90 deg) button; board starts at center.
//  Slider 0-180, step buttons (1/5/10/45/90 deg), quick 0/90/180, exact angle,
//  and an advanced raw-pulse box (400-2600 us) to reach the servo's physical ends.
// To go back to the brooch: open brooch_mvp_qwiic and upload it.
#include <WiFi.h>
#include <WebServer.h>

const char* AP_SSID = "Brooch-Servo";
const char* AP_PASS = "brooch123";   // at least 8 characters
const int MIN_US = 400;   // widest pulse range most hobby servos accept
const int MAX_US = 2600;  // (0 deg = 500 us, 180 deg = 2500 us)

WebServer server(80);
int angle = 90;   // center / neutral

int pulseUs = 1500;

void writeUs(int us) {
  pulseUs = constrain(us, MIN_US, MAX_US);
  ledcWrite(D2, (uint32_t)(pulseUs * 16383.0 / 20000.0));
  angle = (int)round((pulseUs - 500) * 180.0 / 2000.0);  // may be <0 or >180 at the extremes
  Serial.printf("Servo angle: %d (pulse %d us)\n", angle, pulseUs);
}

void moveTo(int a) { writeUs(500 + (int)round(a * 2000.0 / 180.0)); }

String state() { return String(angle) + "," + String(pulseUs); }

const char PAGE[] PROGMEM = R"HTML(<!DOCTYPE html>
<html><head><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Brooch Servo</title>
<style>
body{font-family:-apple-system,system-ui,sans-serif;text-align:center;margin:0;padding:20px;background:#f4f1ea;color:#222}
h1{font-size:20px;margin:0}
#a{font-size:64px;font-weight:700;margin:8px 0 0}
#u{color:#666;margin-bottom:8px}
.row{display:flex;gap:10px;justify-content:center;margin:12px 0;flex-wrap:wrap}
button{font-size:20px;padding:16px 0;width:130px;border:0;border-radius:14px;background:#1f4fa8;color:#fff}
button:active{opacity:.7}
.s button{width:56px;font-size:16px;padding:10px 0;background:#ccc;color:#222}
.s button.on{background:#222;color:#fff}
input[type=range]{width:100%;height:40px}
input[type=number]{font-size:20px;width:90px;padding:10px;border-radius:10px;border:1px solid #aaa;text-align:center}
.go{width:80px;background:#444}
.c{width:100%;max-width:300px;background:#c33;font-size:24px}
.q button{width:80px;font-size:16px;background:#6a5;padding:12px 0}
details{margin-top:18px;text-align:left}
p{color:#666;font-size:13px}
</style></head><body>
<h1>Brooch servo</h1>
<div id="a">--&deg;</div><div id="u"></div>
<div class="row"><button class="c" onclick="set(90)">Center (90&deg;)</button></div>
<input id="r" type="range" min="0" max="180" step="1" oninput="slide(this.value)">
<div class="row s" id="steps"></div>
<div class="row"><button onclick="step(-1)">&#8634; &minus;<span class="sv">10</span>&deg;</button><button onclick="step(1)">+<span class="sv">10</span>&deg; &#8635;</button></div>
<div class="row q"><button onclick="set(0)">0&deg;</button><button onclick="set(90)">90&deg;</button><button onclick="set(180)">180&deg;</button></div>
<div class="row"><input id="v" type="number" min="0" max="180" placeholder="deg"><button class="go" onclick="go()">Go</button></div>
<details><summary>Advanced: raw pulse (beyond 0&ndash;180&deg;)</summary>
<p>Center = 90&deg; = 1500&nbsp;&micro;s. 500&nbsp;&micro;s &asymp; 0&deg;, 2500&nbsp;&micro;s &asymp; 180&deg;. Range 400&ndash;2600. Past the servo's stop it will buzz &mdash; back off right away.</p>
<div class="row"><input id="pu" type="number" min="400" max="2600" step="10" placeholder="&micro;s"><button class="go" onclick="pulse()">Send</button></div>
</details>
<script>
var st=10,t=null;
var S=[1,5,10,45,90],box=document.getElementById('steps');
S.forEach(function(n){var b=document.createElement('button');b.textContent=n+'°';b.onclick=function(){st=n;mark()};box.appendChild(b)});
function mark(){[].forEach.call(box.children,function(b,i){b.className=S[i]==st?'on':''});[].forEach.call(document.querySelectorAll('.sv'),function(e){e.textContent=st})}
function show(t){var p=t.split(',');document.getElementById('a').innerHTML=p[0]+'&deg;';document.getElementById('u').textContent=(p[1]||'')+' µs';document.getElementById('r').value=p[0]}
function call(u){fetch(u).then(function(r){return r.text()}).then(show).catch(function(){document.getElementById('a').textContent='?'})}
function step(d){call('/step?d='+(d*st))}
function set(a){call('/set?a='+a)}
function go(){var v=document.getElementById('v').value;if(v!=='')set(v)}
function pulse(){var v=document.getElementById('pu').value;if(v!=='')call('/us?u='+v)}
function slide(v){document.getElementById('a').innerHTML=v+'&deg;';clearTimeout(t);t=setTimeout(function(){set(v)},60)}
mark();call('/angle');
</script></body></html>)HTML";

void setup() {
  Serial.begin(115200);
  delay(1000);
  ledcAttach(D2, 50, 14);
  moveTo(90);  // start at center (neutral)

  WiFi.softAP(AP_SSID, AP_PASS);
  Serial.printf("Join Wi-Fi \"%s\" (password %s), then open http://%s\n",
                AP_SSID, AP_PASS, WiFi.softAPIP().toString().c_str());

  server.on("/", []() { server.send_P(200, "text/html", PAGE); });
  server.on("/angle", []() { server.send(200, "text/plain", state()); });
  server.on("/step", []() {
    moveTo(angle + server.arg("d").toInt());
    server.send(200, "text/plain", state());
  });
  server.on("/set", []() {
    moveTo(server.arg("a").toInt());
    server.send(200, "text/plain", state());
  });
  server.on("/us", []() {
    writeUs(server.arg("u").toInt());
    server.send(200, "text/plain", state());
  });
  server.begin();
}

void loop() {
  server.handleClient();
  delay(2);
}
