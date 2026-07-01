from environment import ExamHallEnvironment


class ExamHallAgent:
    """Abstract base agent for all Exam Hall Agent variants.

    Subclasses implement only reason(state) -> str.
    The run() method drives the full Perception-Action loop.
    """

    GOAL_THRESHOLD = 0.75

    def __init__(self, env: ExamHallEnvironment):
        self.env = env
        self.history = []
        self.step_count = 0

    def perceive(self) -> dict:
        """Gather current hall state."""
        return self.env.get_state()

    def reason(self, state: dict) -> str:
        """Select an action. Must be overridden by subclasses."""
        raise NotImplementedError('Subclasses must implement reason()')

    def act(self, action: str) -> str:
        """Execute action in the environment."""
        return self.env.apply_action(action)

    def evaluate(self, state: dict) -> float:
        """Return the current performance metric."""
        return state['student_performance_score']

    def run(self, steps: int = 10):
        """Run the Perception-Action loop for up to N steps."""
        print(f'\n--- Starting {self.__class__.__name__} for {steps} steps ---')
        for _ in range(steps):
            self.step_count += 1
            state = self.perceive()
            action = self.reason(state)
            self.act(action)
            new_state = self.perceive()
            score = self.evaluate(new_state)
            self.history.append({
                'step': self.step_count,
                'action': action,
                'performance': score,
            })
            print(
                f'  Step {self.step_count:02d} | '
                f'Action: {action:<22} | '
                f'Performance Score: {score:.3f}'
            )
            if score >= self.GOAL_THRESHOLD:
                print('  >>> GOAL ACHIEVED! Optimal exam conditions reached.')
                break
        self._print_summary()

    def _print_summary(self):
        final = self.history[-1]['performance'] if self.history else 0.0
        goal_reached = any(h['performance'] >= self.GOAL_THRESHOLD for h in self.history)
        print(
            f'\n--- Summary: {self.step_count} steps | '
            f'Final Performance Score: {final:.3f} | '
            f'Goal: {"REACHED" if goal_reached else "NOT REACHED"} ---\n'
        )
