import pandas as pd
import MetaTrader5 as mt5
from typing import List, Dict, Any, Optional


class Calculator:
    @staticmethod
    def calculate_total_lots(deals: List[Dict[str, Any]]) -> Optional[float]:
        if not deals:
            return 0.0
        
        df = pd.DataFrame(deals)
        
        # Filter for entry deals (IN), excluding balance operations
        entry_deals = df[df['entry'] == mt5.DEAL_ENTRY_IN]
        
        if entry_deals.empty:
            return 0.0
        
        # Sum the volume (lots)
        total_lots = entry_deals['volume'].sum()
        
        return total_lots