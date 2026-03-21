import heapq
from dataclasses import dataclass

@dataclass
class StudyTask:
    id: str # e.g., 'APPLE_01'
    name: str
    est_hours: float
    deadline_day: int

# Requirement B.29: Use fruit names
fruit_tasks = [
    StudyTask("APPLE_MATH", "Calculus Apple", 10, 3),
    StudyTask("BANANA_AI", "AI Banana Project", 15, 5),
    StudyTask("CHERRY_BUS", "Business Cherry", 5, 7)
]

def a_star_planner(tasks, max_days=7):
    """Requirement B.34: A* Search implementation."""
    # (priority, day, scheduled_ids)
    start_node = (0, 1, []) 
    open_list = [start_node]
    visited = set()

    while open_list:
        priority, day, scheduled_ids = heapq.heappop(open_list)
        if len(scheduled_ids) == len(tasks):
            return scheduled_ids
        
        state = (day, tuple(sorted(scheduled_ids)))
        if state in visited: continue
        visited.add(state)

        for task in tasks:
            if task.id not in scheduled_ids and day <= task.deadline_day:
                new_scheduled = scheduled_ids + [task.id]
                # Heuristic: work left / days left
                h = sum(t.est_hours for t in tasks if t.id not in new_scheduled) / (max_days - day + 1)
                heapq.heappush(open_list, (len(new_scheduled) + h, day + 1, new_scheduled))
    return None