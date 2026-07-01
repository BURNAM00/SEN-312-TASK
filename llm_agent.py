import os

from dotenv import load_dotenv
from openai import OpenAI

from agent_core import ExamHallAgent
from environment import ExamHallEnvironment

load_dotenv()


class LLMExamAgent(ExamHallAgent):
    """Agent that uses OpenAI GPT to reason about exam hall conditions."""

    def __init__(self, env: ExamHallEnvironment, model: str = 'gpt-4o-mini'):
        super().__init__(env)
        api_key = os.environ.get('OPENAI_API_KEY')
        if not api_key:
            raise EnvironmentError(
                'OPENAI_API_KEY not found. Copy .env.example to .env and add your key.'
            )
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def reason(self, state: dict) -> str:
        prompt = f"""You are an AI invigilator managing a smart exam hall.
Current sensor readings:
  - Temperature         : {state['temperature']:.1f}°C   (ideal: 18–22°C)
  - Light level         : {state['light_level']} lux      (ideal: 500–700 lux)
  - Noise level         : {state['noise_level']} dB       (ideal: ≤ 35 dB — strict silence)
  - Humidity            : {state['humidity']}%            (ideal: 40–60%)
  - Exam clock paused   : {'YES' if state['exam_clock_paused'] else 'NO'}
  - Performance score   : {state['student_performance_score']:.3f}  (goal: > 0.75)

Choose EXACTLY ONE action from:
{ExamHallEnvironment.ACTIONS}

Priority: fix noise first (silence is non-negotiable), then temperature, then
humidity, then light. Use PAUSE_EXAM_CLOCK only when performance score is
critically low (< 0.45) and the clock is not already paused.
Reply with ONLY the action name — no explanation, no punctuation.
"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{'role': 'user', 'content': prompt}],
                max_tokens=20,
                temperature=0,
            )
            action = response.choices[0].message.content.strip().upper()
            return action if action in ExamHallEnvironment.ACTIONS else 'NO_OP'
        except Exception as exc:
            print(f'  [LLMExamAgent] API error: {exc} — defaulting to NO_OP')
            return 'NO_OP'


if __name__ == '__main__':
    env = ExamHallEnvironment()
    agent = LLMExamAgent(env)
    agent.run(steps=10)
