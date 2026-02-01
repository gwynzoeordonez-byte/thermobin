#include <WiFi.h>
#include <HTTPClient.h>
#include <OneWire.h>
#include <DallasTemperature.h>

const char* ssid = "WIFI_NAME";
const char* password = "WIFI_PASSWORD";
const char* serverUrl = "http://YOUR_PC_IP:5000/update"; 
const char* myLocation = "Naga City People's Market Bin";

#define MOIST1 26
#define MOIST2 25
#define MOIST3 33
#define ONE_WIRE_BUS 27

OneWire oneWire(ONE_WIRE_BUS);
DallasTemperature sensors(&oneWire);

void setup() {
    Serial.begin(115200);
    WiFi.begin(ssid, password);
    sensors.begin();
}

void loop() {
    if(WiFi.status() == WL_CONNECTED) {
        sensors.requestTemperatures();
        float avgT = (sensors.getTempCByIndex(0) + sensors.getTempCByIndex(1) + sensors.getTempCByIndex(2)) / 3.0;
        
        int m1 = map(analogRead(MOIST1), 4095, 1500, 0, 100);
        int m2 = map(analogRead(MOIST2), 4095, 1500, 0, 100);
        int m3 = map(analogRead(MOIST3), 4095, 1500, 0, 100);
        float avgM = (m1 + m2 + m3) / 3.0;

        HTTPClient http;
        http.begin(serverUrl);
        http.addHeader("Content-Type", "application/json");
        String payload = "{\"location\":\"" + String(myLocation) + "\", \"temp\":" + String(avgT) + ", \"moist\":" + String(avgM) + "}";
        http.POST(payload);
        http.end();
    }
    delay(5000);
}