from abc import ABC, abstractmethod


class BaseExtractor(ABC):
    def __init__(self, connection):
        self.connection = connection

    @abstractmethod
    def extract(self, query):
        pass
