# src/web_ui.py
from flask import Flask, render_template_string
import os
from .report_generator import ReportGenerator
from .cfg_builder import build_cfg
from .analysis_engine import AnalysisEngine
from .config import default_config

app = Flask(__name__)

def generate_html_report(dead_code_issues: List[Tuple[ast.AST, int]], dead_nodes: List[str]) -> str:
    return render_template_string(
        '<h1>Dead Code Issues Report</h1>
        <ul>{% for issue in issues %}<li><p>Line {{ issue[1] }}: Dead code found at {{ type(issue[0]).__name__ }}({{ issue[0].lineno }})</p></li>{% endfor %}</ul>',
        issues=dead_code_issues
    )
@app.route('/analyze', methods=['POST'])
def analyze():
    source_code = request.form['source_code']
    config = default_config()
    generator = ReportGenerator(config)
    dead_code_issues, dead_nodes = generator.generate_report(source_code)
    return generate_html_report(dead_code_issues, dead_nodes)
if __name__ == '__main__':
    app.run(debug=True)