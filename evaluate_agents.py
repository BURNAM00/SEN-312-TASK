import random

from environment import ExamHallEnvironment
from rule_based_agent import RuleBasedExamAgent
from llm_agent import LLMExamAgent


def run_experiment(AgentClass, label: str, seed: int = 42, n_runs: int = 5, **kwargs) -> list:
    """Run an agent class across n_runs seeded environments."""
    results = []
    for i in range(n_runs):
        random.seed(seed + i)
        env = ExamHallEnvironment()
        agent = AgentClass(env, **kwargs)
        agent.run(steps=20)
        final_score = agent.history[-1]['performance']
        steps_to_goal = next(
            (h['step'] for h in agent.history if h['performance'] >= 0.75),
            None,
        )
        results.append({
            'run': i + 1,
            'final_score': final_score,
            'steps_to_goal': steps_to_goal,
        })
    return results


def print_report(label: str, results: list):
    print(f'\n=== EVALUATION REPORT — {label} ===')
    for r in results:
        goal_str = f"Step {r['steps_to_goal']}" if r['steps_to_goal'] else 'Not reached'
        print(f"  Run {r['run']}: Final Score={r['final_score']:.3f} | Goal reached at: {goal_str}")

    n = len(results)
    avg_score = sum(r['final_score'] for r in results) / n
    goal_rate = sum(1 for r in results if r['steps_to_goal']) / n * 100
    successes = [r['steps_to_goal'] for r in results if r['steps_to_goal']]
    avg_steps = sum(successes) / len(successes) if successes else float('inf')

    print(f'\n  Average Final Performance Score : {avg_score:.3f}')
    print(f'  Goal Achievement Rate           : {goal_rate:.0f}%')
    print(f'  Avg Steps to Goal               : {avg_steps:.1f}')


def compare(rule_results: list, llm_results: list):
    print('\n=== HEAD-TO-HEAD COMPARISON ===')
    col = 22

    def avg_score(r): return sum(x['final_score'] for x in r) / len(r)
    def goal_rate(r): return f"{sum(1 for x in r if x['steps_to_goal'])/len(r)*100:.0f}%"
    def avg_steps(r):
        s = [x['steps_to_goal'] for x in r if x['steps_to_goal']]
        return f"{sum(s)/len(s):.1f}" if s else 'N/A'

    rows = [
        ('Avg Final Score',   f'{avg_score(rule_results):.3f}', f'{avg_score(llm_results):.3f}'),
        ('Goal Rate',         goal_rate(rule_results),           goal_rate(llm_results)),
        ('Avg Steps to Goal', avg_steps(rule_results),           avg_steps(llm_results)),
    ]

    print(f"  {'Metric':<{col}} {'Rule-Based':<{col}} {'LLM-Driven':<{col}}")
    print(f"  {'-'*col} {'-'*col} {'-'*col}")
    for label, r_val, l_val in rows:
        print(f"  {label:<{col}} {r_val:<{col}} {l_val:<{col}}")


if __name__ == '__main__':
    print('Running Rule-Based Exam Agent evaluation...')
    rule_results = run_experiment(RuleBasedExamAgent, 'Rule-Based Exam Agent')
    print_report('Rule-Based Exam Agent', rule_results)

    print('\nRunning LLM-Driven Exam Agent evaluation...')
    llm_results = run_experiment(LLMExamAgent, 'LLM-Driven Exam Agent')
    print_report('LLM-Driven Exam Agent', llm_results)

    compare(rule_results, llm_results)
