#include <Wire.h>
#include <LiquidCrystal_I2C.h>
#include <TinyGPS++.h>
#include <SoftwareSerial.h>
#include <DHT.h>

// LCD 16x4
LiquidCrystal_I2C lcd(0x27, 16, 4);

// GPS
int RXPin = 8;
int TXPin = 9;
int GPSBaud = 9600;
TinyGPSPlus gps;
SoftwareSerial gpsSerial(RXPin, TXPin);

// DHT11
#define DHTPIN 2
#define DHTTYPE DHT11
DHT dht(DHTPIN, DHTTYPE);

// Sensor de pH
#define PH_PIN A0
float offset = 0.00;
float slope = -5.7;

// Sensor de Turbidez
int SensorTurbidez = A2;
float voltagem, NTU;

// Controle de telas do GPS
unsigned long lastUpdate = 0;
int tela = 0;

// Controle de alternância linha 3 (V / NTU)
int telaNTU = 0;

float ArredondarPara(float ValorEntrada, int CasaDecimal) {
  float multiplicador = pow(10.0f, CasaDecimal);
  return roundf(ValorEntrada * multiplicador) / multiplicador;
}

void setup() {
  lcd.init();
  lcd.backlight();
  lcd.clear();

  lcd.setCursor(0, 0);
  lcd.print("Arduino PI 2");
  lcd.setCursor(0, 1);
  lcd.print("Trat. de agua");
  delay(2000);

  Serial.begin(9600);
  gpsSerial.begin(GPSBaud);

  dht.begin();
}

void loop() {

  while (gpsSerial.available()) {
    gps.encode(gpsSerial.read());
  }

  if (millis() - lastUpdate >= 1000) {
    lastUpdate = millis();
    atualizarDisplay();
  }
}

void atualizarDisplay() {
  lcd.clear();

  bool gpsOk =
    gps.location.isValid() ||
    gps.date.isValid()     ||
    gps.time.isValid();

  // ====================== LINHA 1 (DHT SEMPRE) ======================
  float umidade = dht.readHumidity();
  float temp = dht.readTemperature();

  lcd.setCursor(0, 1);

  if (isnan(umidade) || isnan(temp)) {
    lcd.print("Erro no DHT11");
  } else {
    lcd.print("U:");
    lcd.print(umidade, 1);
    lcd.print("%  T:");
    lcd.print(temp, 1);
    lcd.print("C");
  }

  // ====================== GPS SEM SINAL ======================
  if (!gpsOk) {
    lcd.setCursor(0, 0);
    lcd.print("GPS sem sinal");

    mostrarPH();
    mostrarNTU();
    return;
  }

  // ====================== GPS COM SINAL ======================
  if (tela == 0) {
    lcd.setCursor(0, 0);
    lcd.print("Lat:");
    lcd.print(gps.location.lat(), 4);
  }
  else if (tela == 1) {
    lcd.setCursor(0, 0);
    lcd.print("Data:");
    lcd.print(gps.date.day());
    lcd.print("/");
    lcd.print(gps.date.month());
  }
  else if (tela == 2) {
    lcd.setCursor(0, 0);
    int h = gps.time.hour() - 3;
    if (h < 0) h += 24;
    lcd.setCursor(0, 0);
    lcd.print("Hora:");
    lcd.print(h);
    lcd.print(":");
    lcd.print(gps.time.minute());
  }

  tela++;
  if (tela > 2) tela = 0;

  mostrarPH();
  mostrarNTU();
}

void mostrarPH() {
  int leitura = analogRead(PH_PIN);
  float volts = leitura * (5.0 / 1023.0);
  float ph = slope * volts + 21.34 + offset;

  lcd.setCursor(0, 2);
  lcd.print("pH:");
  lcd.print(ph, 2);
}

void mostrarNTU() {
  voltagem = 0;
  int N = 200; // número de amostras

  for (int i = 0; i < N; i++) {
    voltagem += (analogRead(SensorTurbidez) / 1023.0) * 5.0;
  }
  voltagem /= N;
  voltagem = ArredondarPara(voltagem, 2);

  NTU = -1120.4 * pow(voltagem, 2) + 5742.3 * voltagem - 4353.8 - 1780;
  if (NTU < 0) NTU = 0;

  lcd.setCursor(0, 3);

  // Alterna a cada segundo
  if (telaNTU == 0) {
    lcd.print("V:");
    lcd.print(voltagem, 2);
  } 
  else {
    lcd.print("N:");
    lcd.print(NTU, 2);
  }

  telaNTU++;
  if (telaNTU > 1) telaNTU = 0;
}

