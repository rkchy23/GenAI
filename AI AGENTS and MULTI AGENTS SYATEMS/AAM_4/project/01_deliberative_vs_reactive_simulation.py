"""
01_deliberative_vs_reactive_simulation.py
------------------------------------------
Simulation comparing Deliberative (Sense-Plan-Act) and Reactive (Sense-Act / Subsumption) agents.
"""

import time
import random

class Environment:
    def __init__(self, size=5):
        self.size = size
        self.obstacles = {(1, 2), (2, 2), (3, 2)}
        self.goal = (4, 4)

    def is_valid(self, pos):
        x, y = pos
        return 0 <= x < self.size and 0 <= y < self.size and pos not in self.obstacles


class DeliberativeAgent:
    """
    Deliberative Agent: Sense -> Plan -> Act
    Builds a full plan upfront using search, then executes it.
    """
    def __init__(self, env):
        self.env = env
        self.pos = (0, 0)
        self.plan = []

    def plan_path(self):
        print("\n[Deliberative Agent] Planning complete route upfront (A* / State Search)...")
        start_time = time.perf_counter()
        
        # Simple BFS / state search
        queue = [[self.pos]]
        visited = {self.pos}
        
        found_path = None
        while queue:
            path = queue.pop(0)
            curr = path[-1]
            if curr == self.env.goal:
                found_path = path
                break
            
            x, y = curr
            for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
                nxt = (x + dx, y + dy)
                if self.env.is_valid(nxt) and nxt not in visited:
                    visited.add(nxt)
                    queue.append(path + [nxt])

        planning_time = (time.perf_counter() - start_time) * 1000
        self.plan = found_path[1:] if found_path else []
        print(f"[Deliberative Agent] Plan generated: {self.plan} (Planning time: {planning_time:.3f} ms)")

    def execute_plan(self):
        print("[Deliberative Agent] Executing pre-computed plan step-by-step...")
        steps = 0
        for step in self.plan:
            self.pos = step
            steps += 1
            print(f"  -> Moved to {self.pos}")
        print(f"[Deliberative Agent] Reached goal in {steps} steps.")


class ReactiveAgent:
    """
    Reactive Agent: Sense -> Act (Subsumption Architecture)
    No global map or upfront planning. Uses simple priority layers:
      Layer 0 (Highest Priority): Avoid Immediate Obstacles
      Layer 1: Move towards Goal Direction
      Layer 2: Wander
    """
    def __init__(self, env):
        self.env = env
        self.pos = (0, 0)

    def step(self):
        start_time = time.perf_counter()
        x, y = self.pos
        gx, gy = self.env.goal
        
        # Layer 1: Move towards goal direction
        candidates = []
        if gx > x: candidates.append((x+1, y))
        if gy > y: candidates.append((x, y+1))
        if gx < x: candidates.append((x-1, y))
        if gy < y: candidates.append((x, y-1))

        # Layer 0: Avoid Obstacles & invalid moves (Subsumes lower choices)
        valid_moves = [c for c in candidates if self.env.is_valid(c)]
        
        if not valid_moves:
            # Layer 2: Fallback Wander
            all_neighbors = [(x+1,y), (x-1,y), (x,y+1), (x,y-1)]
            valid_moves = [n for n in all_neighbors if self.env.is_valid(n)]

        chosen_move = random.choice(valid_moves) if valid_moves else self.pos
        reaction_time = (time.perf_counter() - start_time) * 1000
        self.pos = chosen_move
        return reaction_time

    def run(self):
        print("\n[Reactive Agent] Navigating using instant Subsumption rules (Sense -> Act)...")
        steps = 0
        total_reaction_time = 0
        while self.pos != self.env.goal and steps < 30:
            r_time = self.step()
            total_reaction_time += r_time
            steps += 1
            print(f"  -> Moved to {self.pos} (Reaction time: {r_time:.4f} ms)")
        print(f"[Reactive Agent] Reached goal in {steps} steps (Total reaction time: {total_reaction_time:.3f} ms).")


if __name__ == "__main__":
    env = Environment(size=5)
    print("=" * 60)
    print("SIMULATION: DELIBERATIVE VS REACTIVE ARCHITECTURES")
    print("=" * 60)
    
    # 1. Deliberative Run
    delib = DeliberativeAgent(env)
    delib.plan_path()
    delib.execute_plan()
    
    # 2. Reactive Run
    react = ReactiveAgent(env)
    react.run()
