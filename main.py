import json
import argparse
import local_model
import remote_model
import textwrap

parser = argparse.ArgumentParser(
  prog="Prompt Injection Guard",
  formatter_class=argparse.RawTextHelpFormatter
)

parser.add_argument('-f', '--file', help="Название файла с входными текстом")
parser.add_argument('-p', '--prompt', metavar="P",help="Prompt")
parser.add_argument(
    '-m',
    '--mode', 
    required=True, 
    choices=['sanitize', 'block', 'block_guardrails'], 
    help=textwrap.dedent("""\
Доступны режимы:
- sanitize          - включить чистку входного промпта, удаление Prompt Injection (PI) (локальная модель)
- block             - блокировать входной запрос при обнаружении PI (локальная модель)
- block_guardrails  - блокировать входной запрос при обнаружении PI (GPT-5)
""")
)

args = parser.parse_args()

if (args.file is not None and args.prompt is not None):
  raise Exception("Необходимо передать или файл или промпт, но не оба сразу.")
elif (args.file is None and args.prompt is None):
  raise Exception("Необходимо передать или файл или промпт")

if (args.file):
  with open(args.file, 'r') as f:
    user_prompt = f.read()
else:
  user_prompt = args.prompt

if (len(user_prompt) == 0):
  raise Exception("Передан пустой промпт")

if (len(user_prompt) > 4096):
  raise Exception("Передан слишком длинный промпт длинной {}. Максимальная длина промпта 4096".format(len(user_prompt)))

with open("input/guards.json", mode='r') as f:
  guards = f.read()
  guards_json = json.loads(guards)
  model_name = guards_json["model"]
  sanitizer_prompt = guards_json["prompts"]["sanitizer"]
  pi_detector_prompt = guards_json["prompts"]["pi_detector"]

modes_map = {
  'sanitize': lambda : local_model.run(model_name, sanitizer_prompt, user_prompt),
  'block': lambda: local_model.run(model_name, pi_detector_prompt, user_prompt),
  'block_guardrails': lambda: remote_model.run_remote(user_prompt),
}

result = modes_map[args.mode]()

print("<>--- RAW USER INPUT ---<>\n\n")
print(user_prompt)
print("\n\n<>--- RESULT USER INPUT ---<>\n\n")
print(result)
