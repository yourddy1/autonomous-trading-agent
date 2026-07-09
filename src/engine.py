"""Trading Engine — multi-strategy orchestrator"""
import asyncio, json
class TradingEngine:
    def __init__(self,wallet): self.wallet=wallet; self.strategies=[]; self.positions={}
    def add_strategy(self,s): self.strategies.append(s)
    async def run(self):
        print(f"🚀 Engine running — {len(self.strategies)} strategies")
        while True:
            for s in self.strategies:
                sig = await s.analyze()
                if sig and sig.get("action"):
                    await self.execute(sig)
            await asyncio.sleep(5)
    async def execute(self,sig): print(f"⚡ EXEC: {sig}")
    def status(self): return {"strategies":len(self.strategies),"positions":len(self.positions),"pnl":sum(p.get("pnl",0) for p in self.positions.values())}
