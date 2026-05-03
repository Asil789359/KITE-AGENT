"""
Zerodha Kite Client
Requires kiteconnect lib.
Login flow: manual login_url -> checksum to access_token.
"""
from kiteconnect import KiteConnect, KiteTicker
from ..agent import config  # Wait, pass config

class ZerodhaClient:
    def __init__(self, config):
        self.api_key = config['brokers']['zerodha']['api_key']
        self.api_secret = config['brokers']['zerodha']['api_secret']
        self.kite = KiteConnect(api_key=self.api_key)
        self.access_token = config['brokers']['zerodha'].get('access_token')

    def login(self):
        # Generate login url
        login_url = self.kite.login_url()
        print(f'Login URL: {login_url}')
        # User pastes request_token after login
        # request_token = input('Enter request_token: ')
        # self.access_token = self.kite.generate_session(request_token, api_secret=self.api_secret)['access_token']
        # self.kite.set_access_token(self.access_token)
        print('Login stub. Set access_token in config.')
        self.kite.set_access_token(self.access_token or 'demo')

    def get_positions(self):
        return self.kite.positions()

    def get_quotes(self, symbols):
        return self.kite.quote(symbols)

    def place_order(self, side, symbol, qty, order_type='MARKET'):
        return self.kite.place_order(
            variety=self.kite.VARIETY_REGULAR,
            exchange=self.kite.EXCHANGE_NSE,
            tradingsymbol=symbol,
            transaction_type=side.upper(),
            quantity=qty,
            product=self.kite.PRODUCT_CNC,
            order_type=order_type
        )

# Supports stocks, derivatives. MFs via MIS? Bonds/US limited.

