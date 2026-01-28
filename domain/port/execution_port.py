
from abc import ABC, abstractmethod
from domain.models.Signal import Signal


class ExecutionPort(ABC):

    @abstractmethod
    def execute(self, signal: Signal) -> None:
        pass