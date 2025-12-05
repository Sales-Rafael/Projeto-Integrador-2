// Pino analógico conectado ao módulo de pH
#define PH_PIN A0

// Constantes de calibração (ajuste depois)
float offset = 0.00;     // ajuste fino (ex.: -0.3 ou +0.2 para calibrar)
float slope = -5.7;      // coeficiente da curva pH vs volts (ajustável)

void setup() {
  Serial.begin(9600);
  Serial.println("=== Teste do sensor de pH ===");
  delay(2000);
}

void loop() {
  // Leitura analógica (0–1023) → 0–5V
  int leitura = analogRead(PH_PIN);
  float volts = leitura * (5.0 / 1023.0);

  // Conversão linear aproximada (ajuste fino depois)
  // Fórmula base: pH = slope * volts + offset
  float ph = slope * volts + 21.34 + offset;

  // Impressão no Monitor Serial
  Serial.print("Tensao: ");
  Serial.print(volts, 2);
  Serial.print(" V | pH: ");
  Serial.println(ph, 2);

  delay(1000);
}
