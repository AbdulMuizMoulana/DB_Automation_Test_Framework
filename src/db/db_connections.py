import psycopg
from psycopg.rows import dict_row


class DBClient:
    def __init__(self, host, port, database, user, password):
        self.conn = psycopg.connect(
            host=host,
            port=port,
            dbname=database,
            user=user,
            password=password,
            row_factory=dict_row
        )
        self.conn.autocommit = True

    def cursor(self):
        return self.conn.cursor()

    def close(self):
        if self.conn:
            self.conn.close()
