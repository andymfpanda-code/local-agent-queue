# Local agent queue: dry-run demonstration

Review a fictional ordered task queue before adding any automation. Python 3.9+, no dependencies.

    python queue_demo.py sample.json
    python -m unittest -v

Each record contains a unique nonempty ID and a list of prerequisites, by ID. Prerequisites must appear earlier: missing, forward and self references are rejected for that task. Tasks depending on rejected tasks are blocked; independent tasks remain eligible. The report preserves input order. 'would-run' means eligible in theory only. No commands, subprocesses, LLM calls, sockets or automatic writes. Licensed under the MIT License; see LICENSE.
