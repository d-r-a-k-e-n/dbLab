from config.database import get_cursor


class BaseDAO:
    table_name: str = ""
    columns: list[str] = []
    returning: str = "*"

    def find_all(self) -> list[dict]:
        with get_cursor() as cursor:
            cursor.execute(f"SELECT * FROM {self.table_name} ORDER BY id")
            return cursor.fetchall()

    def find_by_id(self, entity_id: int) -> dict | None:
        with get_cursor() as cursor:
            cursor.execute(
                f"SELECT * FROM {self.table_name} WHERE id = %s",
                (entity_id,),
            )
            return cursor.fetchone()

    def create(self, data: dict) -> dict:
        cols = [c for c in self.columns if c in data]
        placeholders = ", ".join(["%s"] * len(cols))
        column_names = ", ".join(f'"{c}"' if c == "end" else c for c in cols)
        values = [data[c] for c in cols]

        with get_cursor(commit=True) as cursor:
            cursor.execute(
                f"INSERT INTO {self.table_name} ({column_names}) "
                f"VALUES ({placeholders}) RETURNING {self.returning}",
                values,
            )
            return cursor.fetchone()

    def update(self, entity_id: int, data: dict) -> dict | None:
        cols = [c for c in self.columns if c in data]
        if not cols:
            return self.find_by_id(entity_id)

        set_clause = ", ".join(
            f'"{c}" = %s' if c == "end" else f"{c} = %s" for c in cols
        )
        values = [data[c] for c in cols] + [entity_id]

        with get_cursor(commit=True) as cursor:
            cursor.execute(
                f"UPDATE {self.table_name} SET {set_clause} "
                f"WHERE id = %s RETURNING {self.returning}",
                values,
            )
            return cursor.fetchone()

    def delete(self, entity_id: int) -> bool:
        with get_cursor(commit=True) as cursor:
            cursor.execute(
                f"DELETE FROM {self.table_name} WHERE id = %s RETURNING id",
                (entity_id,),
            )
            return cursor.fetchone() is not None
