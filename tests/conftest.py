from collections.abc import Iterator

import duckdb
import pytest

from lab_semantica.data import minimal_fixture
from lab_semantica.database import connect, load_dataset


@pytest.fixture
def connection() -> Iterator[duckdb.DuckDBPyConnection]:
    with connect() as database:
        load_dataset(database, minimal_fixture())
        yield database
