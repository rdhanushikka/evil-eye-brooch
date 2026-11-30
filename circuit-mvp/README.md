# Circuit MVP: Memo Brooch

The XIAO ESP32S3 Sense firmware for the evil-eye brooch.

- **brooch_web/**: main sketch. Pressing the Qwiic Button opens the eyelid (servo on D2) and records the onboard mic to the microSD card as WAV. Pressing again saves the file and closes the eyelid. The board also runs a Wi-Fi hotspot "Brooch-Servo". At http://192.168.4.1 there is a master-control page with a slider, Center, Save CLOSED/OPEN, Record/Stop, and playback of saved recordings.
- **brooch_mvp_qwiic/**: button-only version (no web page).
- **brooch_mvp/**: first version (plain button on D1, LED on D3).
- **tests/**: step-by-step hardware tests (t1 blink … t10 web servo controller).
- **transcribe.py**: transcribes WAVs copied from the SD card into journal.md (faster-whisper).

Board: Arduino IDE, esp32 core, board "XIAO_ESP32S3", PSRAM "OPI". Library: SparkFun Qwiic Button.
