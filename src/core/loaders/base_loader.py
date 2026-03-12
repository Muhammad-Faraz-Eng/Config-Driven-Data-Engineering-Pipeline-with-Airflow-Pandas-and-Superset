from abc import ABC, abstractmethod


class BaseLoader(ABC):
    def __init__(self, connection):
        self.connection = connection

    @abstractmethod
    def load(self, table, query):
        pass
