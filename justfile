# Build Standard v1.2.0 one-word task runner for erdos-142-uniform-doubling-k

default:
    @just --list

setup:
    python3 tasks.py setup

test:
    python3 tasks.py test

reproduce:
    python3 tasks.py reproduce

audit:
    python3 tasks.py audit

checksums:
    python3 tasks.py checksums
