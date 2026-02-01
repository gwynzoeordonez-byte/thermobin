#include <WiFi.h>
#include <HTTPClient.h>
#include <HardwareSerial.h>

const char* ssid = "WIFI_NAME";
const char* serverUrl = "http://YOUR_PC_IP:5000/update";
const char* myLocation = "Naga City People's Market Bin";

#define DE_RE_PIN 4
HardwareSerial RS485Serial(2);

// [Insert your calculateCRC and readNPKValue functions here from your original NPK code]

void setup() {
    Serial.begin(115200);
    RS485Serial.begin(4800, SERIAL_8N1, 16, 17);
    pinMode(DE_RE_PIN, OUTPUT);
    WiFi.begin(ssid, "PASSWORD");
}

void loop() {
    if(WiFi.status() == WL_CONNECTED) {
        uint16_t n = readNPKValue(0x0009, "N");
        uint16_t p = readNPKValue(0x000B, "P");
        uint16_t k = readNPKValue(0x0010, "K");

        if(n != 0xFFFF) {
            HTTPClient http;
            http.begin(serverUrl);
            http.addHeader("Content-Type", "application/json");
            String payload = "{\"location\":\"" + String(myLocation) + "\", \"n\":" + String(n) + ", \"p\":" + String(p) + ", \"k\":" + String(k) + "}";
            http.POST(payload);
            http.end();
        }
    }
    delay(30000);
}