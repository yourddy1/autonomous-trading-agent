# Autonomous Trading Agent 🤖
Multi-strategy: grid + momentum + risk manager.
```python
from src.engine import TradingEngine
from src.risk import RiskManager
engine=TradingEngine(wallet="0x..."); engine.add_strategy(GridStrategy(90,110))
await engine.run()
```
MIT © yourddy1