"""Momentum Strategy"""
class MomentumStrategy:
    def __init__(self,lookback=20,threshold=0.03): self.lb=lookback; self.th=threshold
    async def analyze(self):
        prices=list(range(100,120))+list(range(120,105))
        mom=(prices[-1]-prices[-self.lb])/prices[-self.lb]
        if mom>self.th: return {"action":"buy","momentum":mom,"confidence":min(100,int(mom*500))}
        elif mom<-self.th: return {"action":"sell","momentum":mom,"confidence":min(100,int(abs(mom)*500))}
        return None
