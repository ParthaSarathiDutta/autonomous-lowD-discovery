"""
CASTING-style continuous-action MCTS (lightweight stub).
Replace scoring and node expansion with your domain logic.
"""
from __future__ import annotations
import math, random, dataclasses, typing as T

@dataclasses.dataclass
class Node:
    state: dict
    parent: "Node|None" = None
    children: list = dataclasses.field(default_factory=list)
    visits: int = 0
    value: float = 0.0

class CastingMCTS:
    def __init__(self, exploration_constant: float = 1.4, playouts: int = 32, max_depth: int = 16):
        self.C = exploration_constant
        self.playouts = playouts
        self.max_depth = max_depth

    def ucb(self, node: Node) -> float:
        if node.visits == 0 or node.parent is None:
            return float("inf")
        return node.value/node.visits + self.C*math.sqrt(math.log(node.parent.visits+1)/(node.visits))

    def select(self, node: Node) -> Node:
        while node.children:
            node = max(node.children, key=self.ucb)
        return node

    def expand(self, node: Node, proposer: T.Callable[[dict], list[dict]]):
        for s in proposer(node.state):
            node.children.append(Node(state=s, parent=node))

    def simulate(self, state: dict, scorer: T.Callable[[dict], float]) -> float:
        # random short playout by jittering continuous vars (strain, twist)
        sim_state = dict(state)
        sim_state["strain"] = max(-0.03, min(0.03, sim_state.get("strain",0.0) + random.uniform(-0.01,0.01)))
        sim_state["twist"]  = max(0.0, min(5.0,  sim_state.get("twist",0.0)  + random.uniform(-0.5,0.5)))
        return scorer(sim_state)

    def backprop(self, node: Node, reward: float):
        while node:
            node.visits += 1
            node.value  += reward
            node = node.parent

    def search(self, root_state: dict, proposer, scorer, budget: int) -> list[dict]:
        root = Node(state=root_state)
        results = []
        for _ in range(budget):
            leaf = self.select(root)
            if leaf.visits == 0:  # evaluate first
                r = self.simulate(leaf.state, scorer)
                self.backprop(leaf, r)
                results.append((r, leaf.state))
                continue
            self.expand(leaf, proposer)
            if not leaf.children:
                # dead end
                r = self.simulate(leaf.state, scorer)
                self.backprop(leaf, r)
                results.append((r, leaf.state))
                continue
            child = random.choice(leaf.children)
            r = self.simulate(child.state, scorer)
            self.backprop(child, r)
            results.append((r, child.state))
        # return unique states sorted by reward desc
        seen, uniq = set(), []
        for r, s in sorted(results, key=lambda x: x[0], reverse=True):
            key = json.dumps(s, sort_keys=True)
            if key not in seen:
                seen.add(key); uniq.append(s|{"score": r})
        return uniq
