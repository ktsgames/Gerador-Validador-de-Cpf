import subprocess
import sys
import time

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


processo = None


def executar():
    global processo

    if processo:
        processo.terminate()
        processo.wait()

    processo = subprocess.Popen([sys.executable, "main.py"])


class Monitor(FileSystemEventHandler):

    def on_modified(self, event):

        if event.src_path.endswith(".py"):
            print("Alteração detectada! Reiniciando...")
            time.sleep(0.5)
            executar()


executar()

observador = Observer()
observador.schedule(
    Monitor(),
    path=".",
    recursive=True
)

observador.start()

print("Monitoramento iniciado!")

try:
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    observador.stop()

    if processo:
        processo.terminate()

observador.join()