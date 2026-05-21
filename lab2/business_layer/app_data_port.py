from abc import ABC, abstractmethod


class AppDataPort(ABC):

    @abstractmethod
    def save_app(self, app):
        pass

    @abstractmethod
    def get_all_apps(self):
        pass
