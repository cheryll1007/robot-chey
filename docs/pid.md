# PID Controller

Program PID digunakan untuk mengatur sistem agar mencapai nilai setpoint.

## Parameter
- Kp: Proportional gain
- Ki: Integral gain
- Kd: Derivative gain

## Cara Kerja
PID menghitung error antara setpoint dan nilai pengukuran.
Output kontrol dihasilkan dari komponen proportional, integral, dan derivative.

## Implementasi
Program dibuat menggunakan Python pada file `firmware/pid/pid_controller.py`.
