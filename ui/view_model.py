import threading
import logging
from datetime import datetime
from typing import Callable, Optional
from core.mt5_service import MT5Service
from core.calculator import Calculator
from utils.config_manager import ConfigManager


logger = logging.getLogger(__name__)


class ViewModel:
    def __init__(self, config_manager: ConfigManager):
        self.config_manager = config_manager
        self.mt5_service = MT5Service()
        self.calculator = Calculator()
        self.on_result: Optional[Callable[[float], None]] = None
        self.on_error: Optional[Callable[[str], None]] = None

    def set_mt5_path(self, path: str) -> None:
        self.config_manager.set_mt5_path(path)
        self.mt5_service = MT5Service(path)

    def get_mt5_path(self) -> Optional[str]:
        return self.config_manager.get_mt5_path()

    def calculate_total_lots_async(self, start_date: datetime, end_date: datetime) -> None:
        def worker():
            try:
                logger.info("Starting calculation")
                if not self.mt5_service.initialize():
                    raise RuntimeError("Failed to connect to MT5")
                
                deals = self.mt5_service.get_deals(start_date, end_date)
                total_lots = self.calculator.calculate_total_lots(deals)
                
                logger.info(f"Calculation complete: {total_lots} lots")
                if self.on_result:
                    self.on_result(total_lots)
            except Exception as e:
                logger.error(f"Error during calculation: {e}")
                if self.on_error:
                    self.on_error(str(e))
            finally:
                self.mt5_service.shutdown()
        
        thread = threading.Thread(target=worker, daemon=True)
        thread.start()