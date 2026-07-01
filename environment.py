import random


class ExamHallEnvironment:
    """Simulated exam hall environment for the Exam Hall Agent.

    Four monitored variables: temperature, light level, noise level, humidity.
    The agent's goal is to keep student_performance_score above 0.75.
    """

    # Ideal ranges for an exam setting
    IDEAL = {
        'temp':     (18, 22),    # cooler than a study room aids alertness
        'light':    (500, 700),  # brighter for reading exam papers
        'noise':    (30, 35),    # stricter silence requirement
        'humidity': (40, 60),    # percent relative humidity
    }

    ACTIONS = [
        'COOL_ROOM', 'HEAT_ROOM',
        'INCREASE_LIGHT', 'REDUCE_LIGHT',
        'MUTE_NOISE',
        'DEHUMIDIFY', 'HUMIDIFY',
        'PAUSE_EXAM_CLOCK',
        'NO_OP',
    ]

    def __init__(self):
        self.state = {
            'temperature':          random.uniform(15, 35),
            'light_level':          random.randint(100, 900),
            'noise_level':          random.randint(30, 80),
            'humidity':             random.randint(20, 85),
            'student_performance_score': 0.5,
            'exam_clock_paused':    False,
        }

    def get_state(self) -> dict:
        """Perception: return a snapshot of current hall state."""
        return self.state.copy()

    def apply_action(self, action: str) -> str:
        """Apply an agent action and update the performance score."""
        if action == 'COOL_ROOM':
            self.state['temperature'] = max(15, self.state['temperature'] - 2)
        elif action == 'HEAT_ROOM':
            self.state['temperature'] = min(35, self.state['temperature'] + 2)
        elif action == 'INCREASE_LIGHT':
            self.state['light_level'] = min(1000, self.state['light_level'] + 100)
        elif action == 'REDUCE_LIGHT':
            self.state['light_level'] = max(0, self.state['light_level'] - 100)
        elif action == 'MUTE_NOISE':
            self.state['noise_level'] = max(30, self.state['noise_level'] - 5)
        elif action == 'DEHUMIDIFY':
            self.state['humidity'] = max(20, self.state['humidity'] - 10)
        elif action == 'HUMIDIFY':
            self.state['humidity'] = min(90, self.state['humidity'] + 10)
        elif action == 'PAUSE_EXAM_CLOCK':
            # Extension task: when conditions are severely degraded, pause the
            # exam clock so students are not penalised while the hall is being
            # corrected. Clock remains paused until conditions normalise.
            self.state['exam_clock_paused'] = True
        elif action == 'NO_OP':
            pass

        self._update_performance_score()
        return f"Action '{action}' applied. New state: {self.state}"

    def _update_performance_score(self):
        """Compute student performance score from all four hall conditions."""
        t = self.state['temperature']
        l = self.state['light_level']
        n = self.state['noise_level']
        h = self.state['humidity']

        # Temperature: ideal 18–22°C — cooler aids exam concentration
        temp_ok = 1.0 if 18 <= t <= 22 else max(0.0, 1 - abs(t - 20) * 0.09)

        # Light: ideal 500–700 lux — brighter for reading exam papers
        light_ok = 1.0 if 500 <= l <= 700 else max(0.0, 1 - abs(l - 600) * 0.002)

        # Noise: strict silence — any noise above 35 dB is penalised heavily
        noise_ok = 1.0 if n <= 35 else max(0.0, 1 - (n - 35) * 0.05)

        # Humidity: ideal 40–60 % — prevents dry eyes and headaches
        humidity_ok = 1.0 if 40 <= h <= 60 else max(0.0, 1 - abs(h - 50) * 0.02)

        # Weighted average — noise is weighted highest in an exam setting
        self.state['student_performance_score'] = round(
            (temp_ok * 0.25 + light_ok * 0.20 + noise_ok * 0.35 + humidity_ok * 0.20),
            3,
        )
