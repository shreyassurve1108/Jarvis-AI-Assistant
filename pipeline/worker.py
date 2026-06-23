import queue
import threading

command_queue = queue.Queue()
tts_queue = queue.Queue()


def start_thread(target):
    threading.Thread(
        target=target,
        daemon=True
    ).start()