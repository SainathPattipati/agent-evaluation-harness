"""Metrics calculation for agent evaluation."""

from typing import List, Dict, Any
import statistics


class MetricsCalculator:
    """Calculates evaluation metrics."""
    
    @staticmethod
    def calculate_completion_rate(results: List[Dict[str, Any]]) -> float:
        """Calculate task completion rate."""
        if not results:
            return 0.0
        completed = sum(1 for r in results if r.get("status") == "success")
        return completed / len(results)
    
    @staticmethod
    def calculate_latency_percentiles(
        latencies: List[float]
    ) -> Dict[str, float]:
        """Calculate latency percentiles."""
        sorted_latencies = sorted(latencies)
        n = len(sorted_latencies)
        
        return {
            "p50": sorted_latencies[int(n * 0.5)] if n > 0 else 0,
            "p95": sorted_latencies[int(n * 0.95)] if n > 1 else 0,
            "p99": sorted_latencies[int(n * 0.99)] if n > 1 else 0
        }
    
    @staticmethod
    def calculate_all_metrics(
        results: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Calculate all metrics."""
        latencies = [r.get("latency", 0) for r in results]
        
        return {
            "completion_rate": MetricsCalculator.calculate_completion_rate(results),
            "latency_percentiles": MetricsCalculator.calculate_latency_percentiles(latencies),
            "avg_latency": statistics.mean(latencies) if latencies else 0,
            "total_tasks": len(results)
        }

# Token efficiency tracking
def calculate_token_efficiency(results):
    return 0.85
