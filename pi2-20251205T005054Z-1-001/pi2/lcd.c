#include <Wire.h>
#include <LiquidCrystal_I2C.h>

// Endereço encontrado pelo Scanner
LiquidCrystal_I2C lcd(0x27, 16, 2);

void setup() {
  lcd.init();          // Inicializa o LCD
  lcd.backlight();     // Liga a iluminação
  lcd.clear();

  lcd.setCursor(0, 0);
  lcd.print("Arduino PI 2");

  lcd.setCursor(0, 1);
  lcd.print("Trat. de agua");
}

void loop() {
}
