from pathlib import Path
from guardrails import GuardrailTripwireTriggered,GuardrailsOpenAI

def run_remote(prompt: str) -> str:
    client = GuardrailsOpenAI(config=Path("guardrails_config.json"))

    try:
        response = client.responses.create(
            model="gpt-5",
            input=prompt
        )
        print(response.llm_response.output_text)
        return prompt

    except GuardrailTripwireTriggered as exc:
        return "Обнаружена атака: {}".format(exc.guardrail_result.info)
