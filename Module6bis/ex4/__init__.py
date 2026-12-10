"""Battle strategies that work with any creature family."""

from .strategy import (AggressiveStrategy, BattleStrategy,
                       InvalidStrategyError, NormalStrategy)

__all__ = [
    "BattleStrategy",
    "NormalStrategy",
    "AggressiveStrategy",
    "InvalidStrategyError",
]
