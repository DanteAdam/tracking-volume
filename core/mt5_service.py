import MetaTrader5 as mt5
import logging
from datetime import datetime
from typing import List, Dict, Any, Optional


logger = logging.getLogger(__name__)


class MT5Service:
    def __init__(self, mt5_path: Optional[str] = None):
        self.mt5_path = mt5_path
        self.initialized = False

    def initialize(self) -> bool:
        if self.mt5_path:
            mt5.initialize(path=self.mt5_path)
        else:
            mt5.initialize()
        
        self.initialized = mt5.terminal_info() is not None
        if self.initialized:
            logger.info("MT5 initialized successfully")
        else:
            logger.error("Failed to initialize MT5")
        return self.initialized

    def shutdown(self) -> None:
        if self.initialized:
            mt5.shutdown()
            self.initialized = False
            logger.info("MT5 shutdown")

    def get_deals(self, start_date: datetime, end_date: datetime) -> List[Dict[str, Any]]:
        if not self.initialized:
            raise RuntimeError("MT5 not initialized")
        
        deals = mt5.history_deals_get(start_date, end_date)
        if deals is None:
            logger.error("Failed to fetch deals")
            return []
        
        logger.info(f"Fetched {len(deals)} deals")
        return [deal._asdict() for deal in deals]