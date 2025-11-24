import llama
from openai import OpenAI

def run(model: str, system_prompt: str, user_prompt: str) -> str:
  r"""
    Запускает локальную модель с заданными системным и пользовательским промптами
  """
  llama_process = llama.run_llama(model)
  try:
    client = OpenAI(
      base_url="http://localhost:8080/v1",
      api_key="not-required"
    )

    res = client.chat.completions.create(
        model="local-model",
        messages=[
          {"role": "system", "content": system_prompt},
          {"role": "user", "content": user_prompt }
          ]
    )
  finally:
    llama_process.kill()

  return res.choices[0].message.content
