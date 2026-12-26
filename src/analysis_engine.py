# src/analysis_engine.py
from typing import List, Tuple, Optional
import ast
from .config import Config
from .cfg_builder import CFGNode, build_cfg

class AnalysisEngine:
    def __init__(self, config: Config):
        self.config = config

    def analyze_dead_code(self, cfg_root_node: CFGNode) -> List[Tuple[ast.AST, int]]:
        dead_nodes = []
        nodes_to_visit = [cfg_root_node]

        while nodes_to_visit:
            current_node = nodes_to_visit.pop()
            for pred in current_node.predecessors:
                if not any(successor in nodes_to_visit or successor is pred for successor in current_node.successors):
                    dead_nodes.append((current_node.node, current_node.lineno))

            for succ in current_node.successors:
                if succ not in nodes_to_visit:
                    nodes_to_visit.append(succ)
        return [node for node, _ in dead_nodes]
