import itertools
import random
import time
from dataclasses import dataclass
from datetime import datetime

from queue import Queue

queue = Queue()
_id_gen = itertools.count(1)
KINDS = ["payment", "delivery", "support", "refund", "account"]

@dataclass(frozen=True)
class Request:
    id: int
    created_at: str
    kind: str
    priority: int


def generate_request() -> Request:
    request = Request(
        id=next(_id_gen),
        created_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        kind=random.choice(KINDS),
        priority=random.randint(1, 5))
    queue.put(request)
    print(f"Generated request: {request} was added to queue")
    return request


def process_request():
    if not queue.empty():
        request = queue.get()
        print(f"Processing request: {request}")
        time.sleep(random.uniform(0.2, 0.8))
        print("Request processed.")
    else:
        print("The queue is empty, no requests to process.")


def main() -> None:
    print("Queue-based Request Processing System started.")
    print("Enter — to generate and process a request,")
    print("'g' — to generate a request,")
    print("'p' — to process a request,")
    print("'q' — to quit.")

    while True:
        cmd = input("> ").strip().lower()

        if cmd in ("q", "quit", "exit"):
            print("The process is finished!")
            break
        elif cmd == "g":
            generate_request()
        elif cmd == "p":
            process_request()
        else:
            generate_request()
            process_request()


if __name__ == "__main__":
    main()
