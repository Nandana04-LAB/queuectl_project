# queuectl_project
QueueCTL is a Python CLI tool for managing background jobs. It supports enqueuing commands, running multiple workers, retrying failed jobs with exponential backoff, and moving permanent failures to a Dead Letter Queue. Jobs are stored in SQLite for persistence.
name: QueueCTL
description: A simple CLI-based background job queue system implemented in Python.
version: 1.0.0
license: MIT
language: Python
python_version: ">=3.10"
dependencies:
  - click
  - sqlite3
setup_instructions:
  - "cd C:\\Users\\Nandana\\queuectl_project"
  - "conda activate queuectl_env"
  - "pip install click"
usage_examples:
  initialize_database: "python -m queuectl.queuectl_cli initdb"
  add_jobs:
    - "python -m queuectl.queuectl_cli enqueue \"echo Hello World\""
    - "python -m queuectl.queuectl_cli enqueue \"timeout /T 2\""
    - "python -m queuectl.queuectl_cli enqueue \"wrongcommand\""
  list_jobs: "python -m queuectl.queuectl_cli list"
  start_worker_continuous: "python -m queuectl.queuectl_cli worker-start"
  start_worker_once: "python -m queuectl.queuectl_cli worker-start --once"
architecture:
  job_lifecycle:
    - pending: waiting to be executed
    - processing: currently running
    - completed: executed successfully
    - failed: failed but retryable
    - dead: moved to Dead Letter Queue after exceeding retries
  persistence: Jobs are stored in SQLite (jobs.db), persists across restarts
  worker_logic:
    - Picks one pending job at a time
    - Executes command via Python subprocess
    - Retries failed jobs with exponential backoff
    - Moves jobs to DLQ if max retries exceeded
assumptions_and_tradeoffs:
  - Windows users must replace Unix sleep with timeout /T
  - Commands are simple shell commands; complex pipelines not tested
  - Single database file (jobs.db) for simplicity
  - No job priority implemented
  - Minimal error handling for demonstration purposes
testing_instructions:
  - "python -m queuectl.queuectl_cli initdb"
  - "python -m queuectl.queuectl_cli enqueue \"echo Test Job\""
  - "python -m queuectl.queuectl_cli enqueue \"wrongcommand\""
  - "python -m queuectl.queuectl_cli worker-start --once"
  - "python -m queuectl.queuectl_cli list"
expected_output:
  - "All jobs:"
  - "ID: 12 | CMD: wrongcommand | STATUS: dead | RETRIES: 3"
  - "ID: 11 | CMD: echo Test Job | STATUS: completed | RETRIES: 0"
