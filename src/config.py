# src/config.py

class Config:
    def __init__(self, output_format='console', debug=False):
        self.output_format = output_format
        self.debug = debug

    @property
def default_config():
    return Config()
