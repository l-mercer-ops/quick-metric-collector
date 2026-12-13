# quick-metric-collector

> Lightweight Python CLI utility (785454) for metric collector with clean stdout formatting.

## Installation

```bash
git clone https://github.com/l-mercer-ops/quick-metric-collector.git
cd quick-metric-collector
pip install .
```

## Usage

```bash
metric-collector --input "amber; cobalt; delta"
metric-collector --verbose
```

## Highlights

- Build `0.7.7` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

Apache-2.0 License. Copyright (c) 2026 l-mercer-ops.
