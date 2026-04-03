import sqlite3
from typing import Any, Dict, List, Optional


def dict_factory(cursor, row):
    d = {}
    for idx, col in enumerate(cursor.description):
        d[col[0]] = row[idx]
    return d


class DatabaseOperator:
    def __init__(self, db_path: str):
        # Connect database
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.conn.row_factory = dict_factory
        self.cursor = self.conn.cursor()

    def _build_create_table_sql(self, table: Dict[str, Any]) -> str:
        """Build CREATE TABLE SQL statement from table schema"""
        columns = []
        foreigns = []
        for column in table["columns"]:
            col_def = f"{column['name']} {column['type']}"
            if column.get("primary_key"):
                col_def += " PRIMARY KEY"
            if column.get("autoincrement"):
                col_def += " AUTOINCREMENT"
            if column.get("nullable") is False:
                col_def += " NOT NULL"
            if "default" in column:
                if column["type"].upper() == "TIMESTAMP" and column["default"] == "CURRENT_TIMESTAMP":
                    col_def += f" DEFAULT (datetime('now', 'localtime'))"
                else:
                    col_def += f" DEFAULT {column['default']}"
            if column.get("foreign"):
                foreign_def = f"FOREIGN KEY ({column['name']}) REFERENCES {column['foreign']['table']} ({column['foreign']['to']})"
                if column["foreign"].get("on_delete"):
                    foreign_def += f" ON DELETE {column['foreign']['on_delete']}"
                foreigns.append(foreign_def)
            columns.append(col_def)

        sql = f"CREATE TABLE IF NOT EXISTS {table['name']} (\n"
        sql += ",\n".join(columns)
        if foreigns:
            sql += ",\n"
            sql += ",\n".join(foreigns)
        sql += "\n)"
        return sql

    def _check_table_exists(self, table_name: str) -> bool:
        """
        Check table exists
        """
        exist = True
        self.cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?", (table_name,))
        if self.cursor.fetchone() is None:
            exist = False

        return exist

    def _update_table_schema(self, table_name: str, table_schema: Optional[Dict[str, Any]] = None):
        """
        Update table schema, pleace make sure the table exists
        """
        self.cursor.execute(f"PRAGMA table_info({table_name})")
        existing_columns = {row["name"]: row for row in self.cursor.fetchall()}

        for item in table_schema:
            if item["name"] not in existing_columns:
                sql = f"ALTER TABLE {table_name} ADD COLUMN {item['name']} {item['type']}"
                if item.get("default"):
                    if item["type"].upper() == "TIMESTAMP" and item["default"] == "CURRENT_TIMESTAMP":
                        col_def += f" DEFAULT (datetime('now', 'localtime'))"
                    else:
                        col_def += f" DEFAULT {item['default']}"

                self.cursor.execute(sql)
                self.conn.commit()

    def init_database(self, tables: list, force: bool = False) -> None:
        """
        initial database tables
        Args:
            tables: List of dictionaries containing table definitions
            force: If True, will drop existing tables before creating new ones
        """
        try:
            for table_obj in tables:
                table_name = table_obj["name"]
                if force:
                    # Drop existing table
                    self.cursor.execute(f"DROP TABLE IF EXISTS {table_name};")
                    create_sql = self._build_create_table_sql(table_obj)
                    self.cursor.execute(create_sql)

                    # Create indexs
                    for index_key in table_obj["indexes"]:
                        self.cursor.execute(
                            f"CREATE INDEX {table_obj['name']}_{index_key}_index ON {table_obj['name']} ({index_key});"
                        )
                elif self._check_table_exists(table_name):
                    # update table schema
                    self._update_table_schema(table_name, table_obj["columns"])
                else:
                    # not exists
                    create_sql = self._build_create_table_sql(table_obj)
                    self.cursor.execute(create_sql)

                    # Create indexs
                    for index_key in table_obj["indexes"]:
                        self.cursor.execute(
                            f"CREATE INDEX {table_obj['name']}_{index_key}_index ON {table_obj['name']} ({index_key});"
                        )
                self.conn.commit()

        except Exception as e:
            raise ValueError(e)


    def insert_one(self, table_name: str, data: Dict[str, Any]) -> None:
        """
        Insert a new record into the specified table
        Args:
            table_name: Name of the table to insert into
            data: Dictionary containing column names and values
        """
        columns = ', '.join(data.keys())
        placeholders = ', '.join(['?'] * len(data))
        sql = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
        self.cursor.execute(sql, tuple(data.values()))
        self.conn.commit()


    def insert_many(self, table_name: str, data_list: List[Dict[str, Any]]) -> None:
        try:
            if not data_list:
                return True
                
            # Use the first record to get column names
            columns = list(data_list[0].keys())
            placeholders = ', '.join(['?'] * len(columns))
            sql = f"INSERT INTO {table_name} ({', '.join(columns)}) VALUES ({placeholders})"
            
            # Convert list of dicts to list of tuples
            values = [tuple(record.values()) for record in data_list]
            
            # Execute many
            self.cursor.executemany(sql, values)
            self.conn.commit()
            
        except Exception as e:
            self.conn.rollback()
    
    def get_one(self, table_name: str, conditions: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
        """
        Get a single record from the specified table
        Args:
            table_name: Name of the table to query
            conditions: Dictionary containing column names and values for filtering
        Returns:
            A dictionary representing the record, or None if not found
        """
        sql = f"SELECT * FROM {table_name}"
        if conditions:
            where_clause = ' AND '.join([f"{k} = ?" for k in conditions.keys()])
            sql += f" WHERE {where_clause}"
            self.cursor.execute(sql, tuple(conditions.values()))
        else:
            self.cursor.execute(sql)
        
        return self.cursor.fetchone()

    def get_all(self, table_name: str, conditions: Optional[Dict[str, Any]] = None, order_by: Optional[str] = None,) -> List[Dict[str, Any]]:
        """
        Get all records from the specified table
        Args:
            table_name: Name of the table to query
            conditions: Dictionary containing column names and values for filtering
        Returns:
            A list of dictionaries representing the records
        """
        sql = f"SELECT * FROM {table_name}"
        params = []
        if conditions:
            wheres = []
            for k, v in conditions.items():
                if k.endswith("__ne"):
                    field = k[:-4]
                    wheres.append(f"{field} != ?")
                    params.append(v)
                else:
                    wheres.append(f"{k} = ?")
                    params.append(v)

            # where_clause = ' AND '.join([f"{k} = ?" for k in conditions.keys()])
            sql += f" WHERE " + " AND ".join(wheres)
            params = list(conditions.values())
        if order_by:
            sql += f" ORDER BY {order_by}"
        self.cursor.execute(sql, tuple(params))
        return self.cursor.fetchall()
    

    def update_one(self, table_name: str, data: Dict[str, Any], identifier: Dict[str, Any]) -> bool:
        """
        Update a record in the specified table by id or name.
        Args:
            table_name: Name of the table to update
            data: Dictionary of columns and new values to set
            identifier: Dictionary with one key, e.g., {'id': 1} or {'name': 'xxx'}
        Returns:
            True if update succeeded, False otherwise
        """
        if not identifier or len(identifier) != 1:
            raise ValueError("Identifier must be a dict with a single key (id or name).")
        set_clause = ", ".join([f"{k} = ?" for k in data.keys()])
        id_key, id_value = list(identifier.items())[0]
        sql = f"UPDATE {table_name} SET {set_clause} WHERE {id_key} = ?"
        try:
            self.cursor.execute(sql, tuple(data.values()) + (id_value,))
            self.conn.commit()
            return self.cursor.rowcount > 0
        except Exception as e:
            self.conn.rollback()
            return False
        

    def upsert_one(self, table_name: str, data: Dict[str, Any], identifier: Dict[str, Any]) -> bool:
        """
        Update a record if it exists, otherwise insert a new one.
        Args:
            table_name: Name of the table
            data: Dictionary of columns and values to insert or update
            identifier: Dictionary with one key to uniquely identify the record (e.g., {'id': 1} or {'name': 'xxx'})
        Returns:
            True if update or insert succeeded, False otherwise
        """
        try:
            existing = self.get_one(table_name, identifier)
            if existing:
                # Update
                return self.update_one(table_name, data, identifier)
            else:
                # Insert (merge identifier and data)
                insert_data = data.copy()
                insert_data.update(identifier)
                self.insert_one(table_name, insert_data)
                return True
        except Exception as e:
            self.conn.rollback()
            return False


    def delete_one(self, table_name: str, id: int) -> bool:
        try:
            sql = f"DELETE FROM {table_name} WHERE id = ?"
            self.cursor.execute(sql, (id,))
            self.conn.commit()
            return True
        except Exception:
            self.conn.rollback()
            return False

    def close(self) -> None:
        """
        Close the database connection
        """
        self.cursor.close()
        self.conn.close()