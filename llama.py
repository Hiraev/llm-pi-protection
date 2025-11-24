import subprocess
import time

def run_llama(model_name: str):
    r"""
        Запуск локальной LLM на порту 8080 с именем model_name
        GGUF модель должна находиться в папке models

        return: процесс с запущенной LLM
    """

    p = subprocess.Popen(
       ['llama.cpp/build/bin/llama-server', '--model', 'models/{}'.format(model_name), '--port', '8080', '--gpu-layers', '999'],
       stderr=subprocess.PIPE,
       text=True,
       )
    while ('srv  update_slots: all slots are idle' not in p.stderr.readline()):
      continue
    time.sleep(1)
    return p
