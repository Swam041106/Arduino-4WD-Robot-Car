#define IN1 3
#define IN2 9
#define IN3 5
#define IN4 6
 
const int motorSpeed = 50; // 0 to 255
 
void setup() {
  Serial.begin(9600);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
 
  stopCar();
}
 
void loop() {
  if (Serial.available() > 0) {
    String cmd = Serial.readStringUntil('\n'); // read full command until newline
    cmd.trim(); // remove spaces and carriage returns
 
    if (cmd.equalsIgnoreCase("forward")) moveForward();
    else if (cmd.equalsIgnoreCase("back")) moveBackward();
    else if (cmd.equalsIgnoreCase("left")) moveLeft();
    else if (cmd.equalsIgnoreCase("right")) moveRight();
    else if (cmd.equalsIgnoreCase("stop")) stopCar();
  }
}
 
void moveForward() {
  analogWrite(IN1, motorSpeed);
  digitalWrite(IN2, LOW);
 
  digitalWrite(IN3, LOW);
  analogWrite(IN4, motorSpeed); // swapped
}
 
void moveBackward() {
  digitalWrite(IN1, LOW);
  analogWrite(IN2, motorSpeed);
 
  analogWrite(IN3, motorSpeed);
  digitalWrite(IN4, LOW);
}
 
void moveLeft() {
  // Right motor FORWARD
  analogWrite(IN1, motorSpeed);
  digitalWrite(IN2, LOW);
 
  // Left motor BACKWARD
  analogWrite(IN3, motorSpeed);
  digitalWrite(IN4, LOW);
}
 
void moveRight() {
  digitalWrite(IN1, LOW);
  analogWrite(IN2, motorSpeed);
 
  digitalWrite(IN3, LOW);
  analogWrite(IN4, motorSpeed);
}
 
void stopCar() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}
