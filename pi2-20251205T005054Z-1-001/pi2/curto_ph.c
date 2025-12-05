int pH;
float voltagem;

void setup()
{
  Serial.begin(9600);
  pinMode(pH, INPUT);
}

void loop()
{
  pH = analogRead(A0);
  voltagem = pH * (5.0 / 1023.0);
  Serial.println(voltagem);
  delay(500);
}

// int pH;
// float voltagem;

// void setup()
// {
//   Serial.begin(9600);
//   pinMode(pH, INPUT);
// }

// void loop()
// {
//   pH = analogRead(A0);
//   voltagem = pH * (5.0 / 1023.0) * 0.9578544061302682;
//   Serial.println(voltagem);
//   delay(500);
// }