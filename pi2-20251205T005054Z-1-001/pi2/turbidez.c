int SensorTurbidez = A2;
float voltagem, NTU;

void setup() {
  Serial.begin(9600);
}

void loop() {
  voltagem = 0;
  int N = 200; // número de amostras

  for (int i = 0; i < N; i++) {
    voltagem += (analogRead(SensorTurbidez) / 1023.0) * 5.0;
  }
  voltagem /= N;
  voltagem = ArredondarPara(voltagem, 2);

  NTU = -1120.4 * pow(voltagem, 2) + 5742.3 * voltagem - 4353.8 - 1476.97;
  if (NTU < 0) NTU = 0;

  Serial.print("Voltagem: ");
  Serial.print(voltagem);
  Serial.print(" V  |  Turbidez: ");
  Serial.print(NTU);
  Serial.println(" NTU");

  delay(1000);
}

float ArredondarPara(float ValorEntrada, int CasaDecimal) {
  float multiplicador = pow(10.0f, CasaDecimal);
  return roundf(ValorEntrada * multiplicador) / multiplicador;
}
