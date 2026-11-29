from queue import Empty, Full, Queue
from threading import Event, Thread
from time import monotonic, monotonic_ns, sleep

queue = Queue(maxsize=3)
episode = {}
dropped = 0

def put(event):
    global dropped
    try:
        queue.put_nowait(event)
    except Full:
        dropped += 1

def on_capture(device, failed, stamp):
    if failed:
        if device in episode:
            first, repeats = episode[device]
            episode[device] = first, repeats + 1
        else:
            episode[device] = stamp, 0
            put(("failed", device, stamp, 0))
    elif device in episode:
        first, repeats = episode.pop(device)
        put(("recovered", device, first, repeats))

sink_entered, resume_sink = Event(), Event()
delivered, attempts = [], []

def sink(event):
    attempts.append(event)
    if not delivered:
        sink_entered.set()
        assert resume_sink.wait(3), "fixture failed to release the stalled sink"
        if len(attempts) == 1:
            raise OSError("temporary fixture outage")
    delivered.append(event)

def report():
    pending = queue.get(timeout=2)
    while pending is not None:
        try:
            sink(pending)
        except OSError:
            continue  # Fixture permits one retry. Production owns retry and stop limits.
        try:
            pending = queue.get_nowait()
        except Empty:
            pending = None

on_capture("A", True, 0)
worker = Thread(target=report, daemon=True)
worker.start()
assert sink_entered.wait(3)
start = monotonic()
durations = []
for tick in range(1, 31):
    sleep(max(0, start + tick / 100 - monotonic()))
    before = monotonic_ns()
    on_capture("A", True, tick)
    durations.append(monotonic_ns() - before)
on_capture("A", False, 31)
on_capture("B", True, 32)
on_capture("B", False, 33)
on_capture("C", True, 34)
on_capture("C", False, 35)
assert worker.is_alive() and not delivered
assert queue.full() and dropped == 2
resume_sink.set()
worker.join(3)
assert not worker.is_alive()
assert attempts[:2] == [("failed", "A", 0, 0)] * 2
assert delivered == [("failed", "A", 0, 0), ("recovered", "A", 0, 30),
                     ("failed", "B", 32, 0), ("recovered", "B", 32, 0)]
assert not episode and queue.empty()
print(f"Stalled-sink capture completed 30 ticks at 100 Hz; max observed callback {max(durations)/1000:.1f} µs.")
print("Recovery replayed the exact pending event, delivered four ordered transitions and reported two drops.")
print("This observation models a wait before sink commit and a synthetic schedule. It confers no real-time or crash durability guarantee.")
