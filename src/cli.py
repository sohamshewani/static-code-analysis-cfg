# src/cli.py
import click
from .report_generator import ReportGenerator
from .config import default_config

@click.group()
def cli():
    pass

@click.command(name='analyze')
@click.argument('source_code', type=click.File('r'))
@click.option('--output_format', type=click.Choice(['console', 'web']), default='console', help='Output format for the report.')
@click.pass_context
def analyze(ctx, source_code, output_format):
    config = ctx.obj.get('config') or default_config()
    generator = ReportGenerator(config)
    dead_code_issues, dead_nodes = generator.generate_report(source_code.read())
    if config.output_format == 'console':
        click.echo('Dead Code Issues:
------------------')
        for issue in dead_code_issues:
            click.echo(f'Line {issue[1]}: Dead code found at {type(issue[0]).__name__}({issue[0].lineno})')
    elif config.output_format == 'web':  # Placeholder for web UI functionality
        pass
@click.command(name='configure')
@click.option('--output_format', type=click.Choice(['console', 'web']), default='console', help='Output format for the report.')
@click.pass_context
def configure(ctx, output_format):
    config = ctx.obj.get('config') or default_config()
    config.output_format = output_format
    click.echo(f'Configuration updated to: {config.output_format}')
cli.add_command(analyze)
cli.add_command(configure)
