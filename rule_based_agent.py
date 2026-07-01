from agent_core import ExamHallAgent
from environment import ExamHallEnvironment


class RuleBasedExamAgent(ExamHallAgent):
    """Expert-system agent using hand-crafted production rules for exam halls.

    Rule priority rationale (exam-specific):
      1. Noise     — silence is non-negotiable in an exam; highest priority
      2. Temperature — cognitive performance drops sharply outside 18-22°C
      3. Humidity  — dry/damp air causes discomfort and headaches over time
      4. Light     — important for reading but less acute than the above
      5. Pause clock — fired only when performance is critically low AND the
                        environment cannot yet be corrected (extension task)
      6. NO_OP     — fallback when all conditions are within ideal ranges
    """

    RULES = [
        # Rule 1: Silence — strictest threshold in an exam setting
        (lambda s: s['noise_level'] > 35,                               'MUTE_NOISE'),

        # Rule 2: Temperature correction
        (lambda s: s['temperature'] > 22,                               'COOL_ROOM'),
        (lambda s: s['temperature'] < 18,                               'HEAT_ROOM'),

        # Rule 3: Humidity correction
        (lambda s: s['humidity'] > 60,                                  'DEHUMIDIFY'),
        (lambda s: s['humidity'] < 40,                                  'HUMIDIFY'),

        # Rule 4: Light correction
        (lambda s: s['light_level'] < 500,                              'INCREASE_LIGHT'),
        (lambda s: s['light_level'] > 700,                              'REDUCE_LIGHT'),

        # Rule 5 (Extension): Pause the exam clock when performance is critically
        # low (< 0.45) and the clock is not already paused. This protects students
        # from time loss while the invigilator corrects conditions.
        (lambda s: (
            s['student_performance_score'] < 0.45
            and not s['exam_clock_paused']
        ),                                                               'PAUSE_EXAM_CLOCK'),

        # Rule 6: Default fallback
        (lambda s: True,                                                 'NO_OP'),
    ]

    def reason(self, state: dict) -> str:
        """Forward chain through rules; return the first matching action."""
        for condition, action in self.RULES:
            if condition(state):
                return action
        return 'NO_OP'


if __name__ == '__main__':
    env = ExamHallEnvironment()
    agent = RuleBasedExamAgent(env)
    agent.run(steps=20)
