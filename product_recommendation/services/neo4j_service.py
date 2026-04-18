from neo4j import GraphDatabase
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

class Neo4jService:
    _instance = None
    _driver = None

    def __new__(cls):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance

    def _get_driver(self):
        if not self._driver:
            config = settings.NEO4J_CONFIG
            self._driver = GraphDatabase.driver(
                config['URI'], 
                auth=(config['USER'], config['PASSWORD']),
                max_connection_pool_size=200
            )
            self.ensure_constraints()
        return self._driver

    def ensure_constraints(self):
        queries = [
            "CREATE CONSTRAINT IF NOT EXISTS FOR (c:Customer) REQUIRE c.id IS UNIQUE",
            "CREATE CONSTRAINT IF NOT EXISTS FOR (p:Product) REQUIRE p.id IS UNIQUE",
            "CREATE CONSTRAINT IF NOT EXISTS FOR (o:Order) REQUIRE o.id IS UNIQUE",
            "CREATE INDEX IF NOT EXISTS FOR (cat:Category) ON (cat.name)"
        ]
        with self._driver.session() as session:
            [session.run(q) for q in queries]

    def run_query(self, query, parameters=None):
        with self._get_driver().session() as session:
            return [record for record in session.run(query, parameters)]

neo4j_service = Neo4jService()
