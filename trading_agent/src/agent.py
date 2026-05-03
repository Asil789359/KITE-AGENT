"""
Unified TradingAgent
Delegates to broker clients.
Supports stocks (NSE/BSE/US), MFs, bonds via broker symbols.
"""
from .brokers.zerodha_client import ZerodhaClient
from .brokers.angel_client import AngelClient
from .brokers.groww_client import GrowwClient

class TradingAgent:
    def __init__(self, broker_name, config):
        self.broker_name = broker_name
        self.config = config
        if broker_name == 'zerodha':
            self.client = ZerodhaClient(config)
        elif broker_name == 'angel':
            self.client = AngelClient(config)
        elif broker_name == 'groww':
            self.client = GrowwClient(config)
        else:
            raise ValueError(f'Unknown broker: {broker_name}')

    def login(self):
        self.client.login()

    def get_positions(self):
        return self.client.get_positions()

    def place_order(self, side, symbol, qty, order_type='MARKET'):
        return self.client.place_order(side, symbol, qty, order_type)

    def get_quotes(self, symbol):
        return self.client.get_quotes([symbol])


