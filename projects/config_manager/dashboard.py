from projects.config_manager.monitor import Monitor
from projects.config_manager.monitor import Parser
from projects.config_manager.monitor import Presenter

class DashboardController:
    def __init__(self, monitor: Monitor, parser: Parser, presenter: Presenter):
        self.monitor = monitor
        self.parser = parser
        self.presenter = presenter

    def run_update(self):
        data = self.monitor.get_new_metrics()
        results = self.parser.analyze(data)
        self.presenter.display(results)