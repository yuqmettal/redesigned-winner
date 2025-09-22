import sqlalchemy
from databases import Database

database = Database('postgres://postgres:postgres@localhost:5532/sami')

metadata = sqlalchemy.MetaData()
dialect = sqlalchemy.dialects.postgresql.dialect()


async def get_db() -> Database:
    if not database.is_connected:
        await database.connect()

    return database

async def create_tables() -> None:
    for table in metadata.tables.values():
        schema = sqlalchemy.schema.CreateTable(table, if_not_exists=True)
        query = str(schema.compile(dialect=dialect))
        await database.execute(query=query)