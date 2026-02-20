"""Pre-built benchmark suites."""

from typing import List, Dict, Any


class BenchmarkSuite:
    """Pre-configured benchmark suite."""
    
    SUITES = {
        "reasoning": [
            {"id": "r1", "domain": "math", "type": "complex"},
            {"id": "r2", "domain": "logic", "type": "inference"}
        ],
        "tool_use": [
            {"id": "t1", "domain": "api", "type": "integration"},
            {"id": "t2", "domain": "search", "type": "retrieval"}
        ]
    }
    
    def __init__(self, suite_name: str):
        """Initialize benchmark suite."""
        self.suite_name = suite_name
        self.tasks = self.SUITES.get(suite_name, [])
    
    def get_tasks(self) -> List[Dict[str, Any]]:
        """Get benchmark tasks."""
        return self.tasks
