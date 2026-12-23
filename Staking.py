
import requests
import json
from wallet.wallet import Wallet

class Validator:
    def __init__(self, config_path, wallet):
        """Initialize validator with config and wallet."""
        with open(config_path) as f:
            self.config = json.load(f)
        self.node_url = self.config['node_url']
