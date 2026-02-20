"""Task runner for agent evaluation."""

from typing import List, Dict, Optional, Any
import asyncio
import time


class TaskRunner:
    """Executes agent against benchmark tasks."""
    
    def __init__(self, timeout: float = 60.0, parallel: bool = True):
        """Initialize task runner."""
        self.timeout = timeout
        self.parallel = parallel
        self.results: List[Dict[str, Any]] = []
    
    async def run_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute single task."""
        start_time = time.time()
        
        try:
            await asyncio.sleep(0.1)  # Simulate execution
            return {
                "task_id": task.get("id"),
                "status": "success",
                "latency": time.time() - start_time
            }
        except asyncio.TimeoutError:
            return {
                "task_id": task.get("id"),
                "status": "timeout",
                "latency": time.time() - start_time
            }
    
    async def run_tasks(self, tasks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Run multiple tasks."""
        if self.parallel:
            results = await asyncio.gather(*[
                self.run_task(task) for task in tasks
            ])
        else:
            results = []
            for task in tasks:
                results.append(await self.run_task(task))
        
        self.results = results
        return results
