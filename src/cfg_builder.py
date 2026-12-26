# src/cfg_builder.py
from typing import List, Tuple
import ast
from .config import Config

class CFGNode:
    def __init__(self, node: ast.AST):
        self.node = node
        self.predecessors: List[CFGNode] = []
        self.successors: List[CFGNode] = []

    def add_predecessor(self, predecessor: 'CFGNode') -> None:
        self.predecessors.append(predecessor)

    def add_successor(self, successor: 'CFGNode') -> None:
        self.successors.append(successor)

class CFGBuilder:
    def __init__(self, config: Config):
        self.config = config

    def build_cfg(self, source_code: str) -> Tuple[CFGNode, List[str]]:
        tree = ast.parse(source_code)
        root_node = CFGNode(tree)
        nodes_stack = [root_node]
        dead_nodes = []

        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.body:
                new_node = CFGNode(node)
                nodes_stack.append(new_node)

            elif isinstance(node, (ast.Return, ast.Raise)):  # End of function/class body
                current_node = nodes_stack.pop()
                current_node.add_successor(root_node)
                root_node.add_predecessor(current_node)

            elif not isinstance(node, (ast.If, ast.With, ast.Try, ast.For, ast.While)) and node.body:
                new_node = CFGNode(node)
                current_node = nodes_stack[-1]
                current_node.add_successor(new_node)
                new_node.add_predecessor(current_node)

            elif isinstance(node, (ast.If, ast.With, ast.Try, ast.For, ast.While)) and node.body:
                for child in node.body:
                    if not isinstance(child, ast.Pass):  # Skip empty blocks
                        current_node = CFGNode(child)
                        nodes_stack.append(current_node)
                        current_node.add_predecessor(nodes_stack[-2])
                        nodes_stack[-2].add_successor(current_node)
            else:
                dead_nodes.append(node.lineno)  # Potential dead code

        return root_node, dead_nodes