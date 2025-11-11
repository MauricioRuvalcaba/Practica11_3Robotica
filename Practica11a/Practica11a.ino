#include<DHT.h>
#include<ArduinoJson.h>
#define pin 4
#define po 32
#define DHTYPE DHT11
DHT dht(pin,DHTYPE);
#define TRIG 5
#define ECHO 2
   

void setup() {
   Serial.begin(115200);
   dht.begin();
   pinMode(TRIG, OUTPUT); 
   pinMode(ECHO, INPUT);

}

void loop() {
  StaticJsonDocument<400> doc;


  delay(2000);
  float h =  dht.readHumidity();
  float t =  dht.readTemperature();

  int valor = map( analogRead(po),100,1000,10,100);

  digitalWrite(TRIG, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);

  long duracion = pulseIn(ECHO, HIGH);
  float distancia = (duracion * 0.0343) / 2;  // distancia en cm
  distancia = distancia / 100.0;             // convertir a metros
  distancia = round(distancia * 100.0) / 100.0; // redondear a 2 decimales


  //doc["labels"] = "Sensor DHT11";
  doc["Humedad"] = h;
  doc["temperatura"] = t;
  doc["Potenciometro"] = valor;
  doc["distancia"] = distancia;


  serializeJson(doc,Serial);
  Serial.println();

  delay(1000);



}
