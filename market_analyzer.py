import random
from datetime import datetime, timedelta


class MarketAnalyzer:
    def __init__(self):
        self.assets = ['EUR/USD', 'GBP/USD', 'USD/JPY', 'AUD/USD', 'BTC/USD',
                       'ETH/USD', 'S&P500', 'OIL', 'GOLD', 'USD/CAD']
        self.registered_ids = {
            '12345678': {'via_bot': True, 'date': '2024-11-15', 'balance': 250.00},
            '87654321': {'via_bot': False, 'date': '2024-10-22', 'balance': 1000.00},
            '11111111': {'via_bot': True, 'date': '2025-01-05', 'balance': 50.00},
        }
        self.signal_history_data = self._generate_history()

    def get_signal(self, asset: str, timeframe: str) -> dict:
        direction = random.choice(['BUY', 'SELL'])
        confidence = random.randint(72, 96)
        rsi = random.randint(25, 75)
        macd = round(random.uniform(-0.005, 0.005), 5)
        bb_pos = random.choice(['Upper Band', 'Middle Band', 'Lower Band'])
        ema_trend = 'Bullish ↑' if direction == 'BUY' else 'Bearish ↓'
        volume = random.choice(['High', 'Medium', 'Low'])
        stoch = random.randint(10, 90)

        return {
            'direction': direction,
            'confidence': confidence,
            'indicators': {
                'RSI (14)': f'{rsi} — {"Oversold 🔴" if rsi < 30 else "Overbought 🟢" if rsi > 70 else "Neutral ⚪"}',
                'MACD': f'{macd:+.5f}',
                'Bollinger Bands': bb_pos,
                'EMA Trend': ema_trend,
                'Volume': volume,
                'Stochastic': f'{stoch}%',
            }
        }

    def get_confidence_bar(self, confidence: int) -> str:
        filled = int(confidence / 10)
        bar = '█' * filled + '░' * (10 - filled)
        color = '🟢' if confidence >= 85 else '🟡' if confidence >= 75 else '🔴'
        return f"{color} `[{bar}] {confidence}%`"

    def get_market_overview(self) -> dict:
        pairs = {
            'EUR/USD': round(random.uniform(-0.5, 0.5), 2),
            'GBP/USD': round(random.uniform(-0.5, 0.5), 2),
            'BTC/USD': round(random.uniform(-3.0, 3.0), 2),
            'GOLD': round(random.uniform(-1.0, 1.0), 2),
            'OIL': round(random.uniform(-2.0, 2.0), 2),
        }
        bullish_count = sum(1 for v in pairs.values() if v > 0)
        sentiment = '🐂 Bullish' if bullish_count >= 3 else '🐻 Bearish'
        volatility_val = random.choice(['Low 😴', 'Medium ⚡', 'High 🔥'])
        summaries = [
            'Markets are showing mixed signals with cautious optimism.',
            'High volatility expected due to upcoming economic events.',
            'Major pairs consolidating near key support levels.',
            'Risk-on sentiment prevails. Emerging markets outperforming.',
        ]
        return {
            'pairs': pairs,
            'sentiment': sentiment,
            'volatility': volatility_val,
            'summary': random.choice(summaries),
        }

    def get_trading_stats(self) -> dict:
        total = random.randint(150, 300)
        wins = int(total * random.uniform(0.68, 0.82))
        losses = total - wins
        return {
            'total': total,
            'wins': wins,
            'losses': losses,
            'winrate': round(wins / total * 100, 1),
            'best_asset': random.choice(self.assets),
            'avg_confidence': random.randint(79, 88),
        }

    def _generate_history(self) -> list:
        history = []
        assets = ['EUR/USD', 'BTC/USD', 'GOLD', 'GBP/USD', 'OIL']
        for i in range(10):
            t = datetime.now() - timedelta(hours=i * 2)
            history.append({
                'asset': random.choice(assets),
                'direction': random.choice(['BUY', 'SELL']),
                'confidence': random.randint(72, 95),
                'result': random.choices(['WIN', 'LOSS'], weights=[75, 25])[0],
                'time': t.strftime('%H:%M %d.%m'),
            })
        return history

    def get_signal_history(self) -> list:
        return self._generate_history()

    def verify_account(self, account_id: str) -> dict:
        if account_id in self.registered_ids:
            data = self.registered_ids[account_id]
            return {
                'registered': True,
                'via_bot': data['via_bot'],
                'date': data['date'],
                'balance': data['balance'],
            }
        return {'registered': False}

    def get_market_news(self) -> list:
        news_pool = [
            {'title': 'Fed Rate Decision', 'desc': 'Federal Reserve holds rates steady amid inflation concerns.', 'time': '14:30 GMT'},
            {'title': 'EUR/USD Technical', 'desc': 'Euro tests key resistance at 1.0950, bulls defending support.', 'time': '12:00 GMT'},
            {'title': 'Bitcoin Update', 'desc': 'BTC consolidates above $95,000 as institutional demand grows.', 'time': '10:15 GMT'},
            {'title': 'Oil Market', 'desc': 'Crude oil rises on supply cut expectations from OPEC+.', 'time': '09:00 GMT'},
            {'title': 'Gold Analysis', 'desc': 'Gold hits new highs as dollar weakens ahead of data.', 'time': '08:30 GMT'},
        ]
        return news_pool[:4]
