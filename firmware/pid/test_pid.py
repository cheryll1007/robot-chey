import unittest
from pid_controller import PID


class TestPID(unittest.TestCase):
    def test_pid_output(self):
        pid = PID(kp=1.0, ki=0.1, kd=0.05)
        output = pid.compute(setpoint=10, measured_value=8, dt=0.1)
        self.assertAlmostEqual(output, 3.02, places=2)


if __name__ == "__main__":
    unittest.main()
