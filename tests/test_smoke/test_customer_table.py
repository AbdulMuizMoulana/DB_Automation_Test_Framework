from datetime import datetime, date
import json
from pathlib import Path

import pytest

from src.db.query_runner import fetch_one, fetch_all, read_sql_file
from src.utils.assertions import assert_not_empty
from pprint import pprint


def json_serializer(obj):
    """Convert datetime/date into string while saving JSON"""
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    raise TypeError(f"Type not serializable: {type(obj)}")


@pytest.mark.smoke
def test_customer_table(db):
    query = read_sql_file("sql/select/get_all_data_from_customer.sql")
    res = fetch_all(db, query)
    # pprint(res)
    print("=================customer ===============")
    print(json.dumps(res, indent=2, default=json_serializer))
    # pprint(res)
    print("=================end ===============")

    assert_not_empty(res)

    # ✅ save to json file


    output_dir = Path("reports/data")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "customer_table.json"
    output_file.write_text(json.dumps(res, indent=2, default=json_serializer), encoding="utf-8")

    print(f"✅ Saved data into: {output_file}")