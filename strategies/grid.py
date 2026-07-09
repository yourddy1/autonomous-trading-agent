"""Grid Trading Strategy"""
class GridStrategy:
    def __init__(self,upper,lower,levels=10): self.u=upper; self.l=lower; self.n=levels
    def grid(self): step=(self.u-self.l)/self.n; return [self.l+i*step for i in range(self.n+1)]
    async def analyze(self):
        price=100
        for g in self.grid():
            if abs(price-g)/g<0.01: return {"action":"grid_hit","price":g,"type":"buy" if price>g else "sell"}
        return None
