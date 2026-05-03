"""Groww API Client
Unofficial REST API. Get access_token from Groww app or docs.
Endpoints: https://api.groww.in
"""
import requests
from ..agent import config  # Stub

class GrowwClient:
    def __init__(self, config):
        self.access_token = config['brokers']['groww']['access_token']
        self.base_url = 'https://api.groww.in/v1'
        self.headers = {'Authorization': f'token {self.access_token}'}

    def login(self):
        print('Groww: Set access_token in config.yaml')

    def get_positions(self):
        resp = requests.get(f'{self.base_url}/portfolio/positions', headers=self.headers)
        return resp.json() if resp.ok else {'error': resp.text}

    def get_quotes(self, symbols):
        # e.g. symbols = ['NSE:RELIANCE']
        params = {'symbols': ','.join(symbols)}
        resp = requests.get(f'{self.base_url}/market-quote', headers=self.headers, params=params)
        return resp.json()

    def place_order(self, side, symbol, qty, order_type='MARKET'):
        order_data = {
            'side': side,
            'quantity': qty,
            'productType': 'INTRADAY',  # DELIVERY, MARGIN
            'orderType': order_type,
            'symbol': symbol,
            'exchange': 'NSE',  # BSE, NFO
            'validity': 'DAY',
            'disclosedQty': 0,
            'price': 0,  # Market
            'triggerPrice': 0
        }
        resp = requests.post(f'{self.base_url}/orders', headers=self.headers, json=order_data)
        return resp.json()

# Groww supports stocks, US stocks (AMC), MFs, bonds? Check docs.

