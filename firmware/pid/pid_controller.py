class PID:
    def __init__(self, kp, ki, kd, integral_limit=10):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.integral = 0
        self.previous_error = 0
        self.integral_limit = integral_limit

    def compute(self, setpoint, measured_value, dt):
        error = setpoint - measured_value

        self.integral += error * dt

        # Anti-windup: limit nilai integral
        self.integral = max(
            -self.integral_limit,
            min(self.integral, self.integral_limit)
        )

        derivative = (error - self.previous_error) / dt

        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        self.previous_error = error
        return output


if __name__ == "__main__":
    pid = PID(kp=1.0, ki=0.1, kd=0.05)
    output = pid.compute(setpoint=10, measured_value=8, dt=0.1)
    print(f"PID Output with Anti-Windup: {output:.2f}")
