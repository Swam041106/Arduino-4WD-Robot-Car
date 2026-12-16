# Arduino-2WD-Robot-Car
This project is a 2-wheel drive (2WD) robotic vehicle controlled via serial terminal commands, featuring standard differential steering alongside custom movement choreographies.

Microcontroller: Arduino (Uno/Nano) running command-parsing firmware with serial interrupt handling.

Actuation & Motor Control: Dual DC motors driven by an H-bridge driver (L298N/L293D) using PWM for speed regulation and digital I/O for polarity switching.

Core Steering: Differential skid-steer control for standard navigation commands (forward, back, left, right, stop).

Custom Routines (Garba Mode): Built-in algorithmic routine executing automated cyclical pivot sequences and rhythmic multi-directional spins to mimic traditional dance patterns.

Extensibility: Easily expandable to wireless serial bridges (Bluetooth HC-05/ESP8266) or gesture/computer-vision input controllers.
