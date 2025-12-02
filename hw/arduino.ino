// ==========================================================
// INVERTED PENDULUM – FINAL EXTENDED VERSION
// Supports: PD, LQR, External MPC (Python)
// Rotary Encoder on Pins 21 (A) & 20 (B)
// Motor Driver: L298N or IBT-2 (recommended)
// ==========================================================

// ----------------------
// ENCODER
// ----------------------
volatile long encoderPos = 0;
const float CPR = 1200.0;       // Change to your encoder CPR

// 0° = upright. YOU MUST CALIBRATE THIS.
float OFFSET = 0.0;

// ----------------------
// MOTOR PINS
// ----------------------
const int ENA = 10;
const int IN1 = 48;
const int IN2 = 50;

const int ENB = 12;
const int IN3 = 44;
const int IN4 = 46;

// ----------------------
// CONTROL GAINS (PD or LQR)
// ----------------------
float Kp = 45.0;   // PD gain
float Kd = 4.5;

// LQR gains (optional)
// float K[4] = {-10.3, -6.5, 120.1, 12.4};  // x, xDot, theta, thetaDot

// ----------------------
// SAFETY + LOOP TIMING
// ----------------------
const float FALL_ANGLE = 45.0;
unsigned long lastTime = 0;
float lastAngle = 0;
float filteredAngleDot = 0;

// Dead-zone compensation (motors don’t move under ~40 PWM)
const int DEAD_ZONE = 40;

// ==========================================================
// QUADRATURE ENCODER ISR
// ==========================================================
void encoderISR() {
  static uint8_t lastState = 0;
  uint8_t A = digitalRead(21);
  uint8_t B = digitalRead(20);
  uint8_t state = (A << 1) | B;

  if (state == 0b00) {
    if (lastState == 0b10) encoderPos++;
    else if (lastState == 0b01) encoderPos--;
  }
  else if (state == 0b01) {
    if (lastState == 0b00) encoderPos++;
    else if (lastState == 0b11) encoderPos--;
  }
  else if (state == 0b11) {
    if (lastState == 0b01) encoderPos++;
    else if (lastState == 0b10) encoderPos--;
  }
  else if (state == 0b10) {
    if (lastState == 0b11) encoderPos++;
    else if (lastState == 0b00) encoderPos--;
  }

  lastState = state;
}

// ==========================================================
// MOTOR CONTROL (with dead-zone compensation)
// ==========================================================
void driveMotors(int pwm) {
  pwm = constrain(pwm, -255, 255);

  if (pwm > 0) {
    pwm = pwm + DEAD_ZONE;
    pwm = constrain(pwm, 0, 255);

    digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW);
    digitalWrite(IN3, HIGH); digitalWrite(IN4, LOW);

    analogWrite(ENA, pwm);
    analogWrite(ENB, pwm);
  }
  else if (pwm < 0) {
    pwm = -pwm + DEAD_ZONE;
    pwm = constrain(pwm, 0, 255);

    digitalWrite(IN1, LOW); digitalWrite(IN2, HIGH);
    digitalWrite(IN3, LOW); digitalWrite(IN4, HIGH);

    analogWrite(ENA, pwm);
    analogWrite(ENB, pwm);
  }
  else {
    analogWrite(ENA, 0);
    analogWrite(ENB, 0);
  }
}

// ==========================================================
// SETUP
// ==========================================================
void setup() {
  Serial.begin(115200);

  pinMode(21, INPUT_PULLUP);
  pinMode(20, INPUT_PULLUP);

  attachInterrupt(digitalPinToInterrupt(21), encoderISR, CHANGE);
  attachInterrupt(digitalPinToInterrupt(20), encoderISR, CHANGE);

  pinMode(ENA, OUTPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);

  pinMode(ENB, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);

  driveMotors(0);
  lastTime = millis();
}

// ==========================================================
// MAIN LOOP (200 Hz)
// ==========================================================
void loop() {

  unsigned long now = millis();
  float dt = (now - lastTime) / 1000.0;

  if (dt >= 0.005) {  // 200 Hz
    lastTime = now;

    long pos;
    noInterrupts(); pos = encoderPos; interrupts();

    // Convert to angle (deg)
    float angle_raw = (pos * 360.0) / CPR;
    float angle = -(angle_raw + OFFSET);  // inverted sign

    // Wrap angle
    while (angle > 180) angle -= 360;
    while (angle < -180) angle += 360;

    // SAFETY
    if (abs(angle) > FALL_ANGLE) {
      driveMotors(0);
      Serial.println("FALL!");
      return;
    }

    // Angle velocity (filtered)
    float angleDot = (angle - lastAngle) / dt;
    lastAngle = angle;
    filteredAngleDot = 0.8 * filteredAngleDot + 0.2 * angleDot;

    // ==========================================
    //            CONTROL LAW SECTION
    // ==========================================

    float u;

    // ----------- PD Control -----------
    u = -(Kp * angle + Kd * filteredAngleDot);

    // ----------- OPTIONAL: LQR ----------- 
    // float x = 0;     // add cart encoder later
    // float xDot = 0;  // compute cart velocity
    // float angleRad = angle * DEG_TO_RAD;
    // float angleDotRad = filteredAngleDot * DEG_TO_RAD;
    // u = -(K[0]*x + K[1]*xDot + K[2]*angleRad + K[3]*angleDotRad);

    // ----------- OPTIONAL: MPC from PC over Serial -----------
    // if(Serial.available()){
    //    u = Serial.parseFloat();  // Python MPC sends control
    // }

    driveMotors((int)u);

    // Debug
    Serial.print(angle);
    Serial.print(",");
    Serial.print(filteredAngleDot);
    Serial.print(",");
    Serial.println(u);
  }
}
