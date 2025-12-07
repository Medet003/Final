"""Handlers with automatic registration via metaclass."""
from typing import Dict, Type
import logging

logger = logging.getLogger(__name__)

class HandlerRegistry:
    _registry: Dict[str, Type] = {}

    @classmethod
    def register(cls, name: str, handler: Type) -> None:
        cls._registry[name] = handler

    @classmethod
    def get(cls, name: str):
        return cls._registry.get(name)

    @classmethod
    def all(cls):
        return cls._registry.copy()

class HandlerMeta(type):
    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        if name != "BaseHandler":
            HandlerRegistry.register(name, cls)
            logger.debug("Registered handler: %s", name)
        return cls

class BaseHandler(metaclass=HandlerMeta):
    def handle(self, *args, **kwargs):
        raise NotImplementedError

class AverageHandler(BaseHandler):
    def handle(self, rows):
        scores = [r["score"] for r in rows]
        return sum(scores) / len(scores) if scores else 0.0

class TopHandler(BaseHandler):
    def handle(self, rows, n=5):
        return sorted(rows, key=lambda r: r["score"], reverse=True)[:n]
