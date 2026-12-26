# src/report_generator.py
from typing import List, Tuple
from .analysis_engine import AnalysisEngine
from .cfg_builder import CFGNode, build_cfg
from .config import Config

class ReportGenerator:
    def __init__(self, config: Config):
        self.config = config
        self.analysis_engine = AnalysisEngine(config)

    def generate_report(self, source_code: str) -> Tuple[List[Tuple[ast.AST, int]], List[str]]:
        cfg_root_node, dead_nodes = build_cfg(source_code)
        dead_code_issues = self.analysis_engine.analyze_dead_code(cfg_root_node)
        return dead_code_issues, dead_nodes
