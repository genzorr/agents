# Improve diagnostic logging

Start with the question the operator needs to answer. For a capture device, that might be which device first failed, how many later errors belonged to that failure, and whether it recovered. Follow the project’s development and operations guidance to find the logger, capture owner, collector, existing event queries and the limits on rates, payloads, retention and latency.

Distinguish diagnostic events from metrics, traces, sensor telemetry, durable audit records and experiment evidence. Requirements about keeping every episode across restart belong with the project’s durable record owner. Follow that contract for the write boundary, acknowledgment, retention and recovery. If the owner or contract is missing, identify the gap before claiming delivery. Diagnostic output can still describe what that owner observed.

Prefer the existing logger and event format. Use stable names, units and correlation only where a reader or consumer needs them. Record a failure once at the boundary that owns the result. A lower layer should report it when it retries, suppresses or recovers it. Keep sensitive and high-volume data out of ordinary events. Test the operator’s query, an actual failure and recovery, and any applicable loss, privacy and performance limits.

## A bounded diagnostic example

A device capture loop can keep per-device failure state, hand off an initial failure and a recovery with a suppressed-repeat count, and let another worker own sink I/O. In this example a bounded queue drops the newest transition on overflow. The drop counter is observable, but both transitions for an episode can be lost. The worker retries the same pending event after one injected error before sink commit.

Run the [capture example](capture_backpressure.py) from the logging guide’s directory with Python 3.

```sh
python3 capture_backpressure.py
```

The fixture runs 30 synthetic 100 Hz ticks while the worker stalls, then checks four retained transitions, two drops and retry of the pending event. It gives one observed callback duration. The in-memory queue and counters disappear on process exit. The example also leaves ambiguous sink acknowledgment, shutdown, persistent retry, concurrent capture owners and production timing outside its proof. Projects that allow lossy diagnostics still need to set their own limits and test the chosen policy.

## Choose the reference you need

| Question | Open |
| --- | --- |
| Which fields and queries should the event support? | [Event contract](event-contract.md) |
| Who configures each logger and owns exception reporting across processes? | [Python and multiprocessing](python-multiprocessing.md) |
| How does logging interact with ROS, deadlines and GPU work? | [Robotics and real-time paths](robotics-realtime.md) |
| Where do durable experiment results and partial runs belong? | [Research runs](research-runs.md) |
| How do events avoid exposing sensitive data? | [Privacy and security](privacy-security.md) |
| What must be measured under pressure, failure and shutdown? | [Performance and delivery reliability](performance-reliability.md) |
| Where do the framework contracts and inherited recommendations come from? | [Sources](sources.md) |
