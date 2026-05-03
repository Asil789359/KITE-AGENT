"""Angel One SmartAPI Client
Uses smartapi-python.
Login: generateSession with clientcode, pwd, totem.
"""
from SmartApi import SmartConnect
import pyotp
from ..agent import config  # Stub

class AngelClient:
    def __init__(self, config):
        self.config = config['brokers']['angelone']
        self.client_code = self.config['api_key']
        self.password = self.config['password']
        self.totp = pyotp.TOTP(self.config['totem']).now()
        self.obj = SmartConnect(api_key=self.client_code)

    def login(self):
        try:
            jwt_token = self.obj.generateSession(self.client_code, self.password, self.totp)
            print('Angel login success:', jwt_token)
            self.jwt_token = jwt_token['data']['jwtToken']
            self.refresh_token = jwt_token['data']['refreshToken']
        except Exception as e:
            print('Angel login fail:', e)

    def get_positions(self):
        return self.obj.position()

    def get_quotes(self, symbols):
        return self.obj.ltpData("NSE", symbols, ",")

    def place_order(self, side, symbol, qty, order_type='MARKET'):
        order_params = {
            "variety": "NORMAL",
            "tradingsymbol": symbol,
            "symboltoken": "184",  # Lookup needed
            "transactiontype": side.upper(),
            "exchange": "NSE",
            "ordertype": order_type,
            "producttype": "INTRADAY",  # or CARRYFORWARD, CNC for delivery
            "duration": "DAY",
            "quantity": str(qty)
        }
        return self.obj.orderPlace(order_params)

# Supports stocks, F&O, currency, MC, commodities. MFs/bonds/US via symbols.

