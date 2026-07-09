"""Risk Manager — position sizing, max drawdown"""
class RiskManager:
    def __init__(self,max_position=0.1,max_drawdown=0.25,stop_loss=0.05):
        self.max_pos=max_position; self.max_dd=max_drawdown; self.sl=stop_loss
        self.trades=[]; self.peak=0; self.current=0
    def approve(self,amount,portfolio_value)->bool:
        return amount/portfolio_value<=self.max_pos and (self.current-self.peak)/self.peak>-self.max_dd if self.peak else True
    def should_stop(self,entry,current)->bool: return (current-entry)/entry<=-self.sl
    def record(self,pnl): self.trades.append(pnl); self.current+=pnl; self.peak=max(self.peak,self.current)
