# Agent Evaluation Harness

**Comprehensive evaluation framework for multi-agent AI systems**

Provides benchmarking, metrics calculation, and comparative analysis for agent performance.

## Features

- Task runner with parallel execution
- Metrics: completion rate, quality, latency (p50/p95/p99), token efficiency
- Pre-built domain-specific benchmarks
- HTML and markdown report generation
- Statistical significance testing
- Version comparison across agent iterations

## Quick Start

```python
from evaluation import TaskRunner, BenchmarkSuite

runner = TaskRunner()
benchmark = BenchmarkSuite("reasoning")
results = runner.run_benchmark(benchmark)
```

## License

MIT License
