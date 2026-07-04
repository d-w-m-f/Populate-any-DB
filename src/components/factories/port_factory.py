from typing import Tuple
from components.ports.abc.generator import GeneratorPort
from components.ports.abc.upfetcher import UpfetcherPort
from components.adapters.generator.postgres import PostgresGenerator
from components.adapters.generator.mongo import MongoGenerator
from components.adapters.upfetcher.postgres import PostgresUpfetcher
from components.adapters.upfetcher.mongo import MongoUpfetcher
from components.ports.abc.monitoring import MonitoringPort
from components.adapters.monitoring.mongo import MongoMonitoring

class PortFactory:
    @staticmethod
    def get_monitoring_adapter() -> MonitoringPort:
        """
        Factory function to return the Monitoring adapter.
        Currently defaults to MongoMonitoring.
        """
        return MongoMonitoring()

    @staticmethod
    def get_generator_adapters(target_identifier: str) -> GeneratorPort:
        """
        Factory function to return the correct Generator and Upfetcher pair
        based on the target database technology.
        """
        if target_identifier == "Postgres":
            return PostgresGenerator()
        elif target_identifier == "MongoDB":
            return MongoGenerator()
        else:
            raise ValueError(f"Unsupported database identifier: {target_identifier}")


    @staticmethod
    def get_upfetcher_adapter(target_identifier: str) -> UpfetcherPort:
        """
        Factory function to return the correct Upfetcher based on the target database technology.
        """
        if target_identifier == "Postgres":
            return PostgresUpfetcher()
        elif target_identifier == "MongoDB":
            return MongoUpfetcher()
        else:
            raise ValueError(f"Unsupported database identifier: {target_identifier}")