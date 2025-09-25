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
        for column in table['columns']:
            col_def = f"{column['name']} {column['type']}"
            if column.get('primary_key'):
                col_def += " PRIMARY KEY"
            if column.get('autoincrement'):
                col_def += " AUTOINCREMENT"
            if column.get('nullable') is False:
                col_def += " NOT NULL"
            if 'default' in column:
                col_def += f" DEFAULT {column['default']}"
            columns.append(col_def)
        
        sql = f"CREATE TABLE IF NOT EXISTS {table['name']} (\n"
        sql += ",\n".join(columns)
        sql += "\n)"
        return sql
    
    def _check_table_exists(self, table_name: str) -> bool:
        """
        Check if a table exists in the database
        Args:
            table_name: Name of the table to check
        Returns:
            bool: True if table exists, False otherwise
        """
        self.cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
            (table_name,)
        )
        return self.cursor.fetchone() is not None
    

    def init_database(self, tables: list, force: bool = False) -> None:
        """
        initial database tables
        Args:
            tables: List of dictionaries containing table definitions
            force: If True, will drop existing tables before creating new ones
        """
        try:
            for table_obj in tables:
                table_name = table_obj['name']
                if force:
                    print("drop table:", table_name)
                    # Drop existing table
                    self.cursor.execute(f"DROP TABLE IF EXISTS {table_name};")
                    create_sql = self._build_create_table_sql(table_obj)
                    self.cursor.execute(create_sql)

                    # Create indexs
                    for index_key in table_obj["indexes"]:
                        self.cursor.execute(
                            f"CREATE INDEX {table_obj['name']}_{index_key}_index ON {table_obj['name']} ({index_key});"
                        )
                    print("create table:", table_name)
                elif not self._check_table_exists(table_name):
                    create_sql = self._build_create_table_sql(table_obj)
                    self.cursor.execute(create_sql)

                    # Create indexs
                    for index_key in table_obj["indexes"]:
                        self.cursor.execute(
                            f"CREATE INDEX {table_obj['name']}_{index_key}_index ON {table_obj['name']} ({index_key});"
                        )
                    print("create table:", table_name)
                self.conn.commit()

        except Exception as e:
            print(f"Database initialization error: {e}")
            raise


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

    def get_all(self, table_name: str, conditions: Optional[Dict[str, Any]] = None,) -> List[Dict[str, Any]]:
        """
        Get all records from the specified table
        Args:
            table_name: Name of the table to query
            conditions: Dictionary containing column names and values for filtering
        Returns:
            A list of dictionaries representing the records
        """
        sql = f"SELECT * FROM {table_name}"
        if conditions:
            where_clause = ' AND '.join([f"{k} = ?" for k in conditions.keys()])
            sql += f" WHERE {where_clause}"
            self.cursor.execute(sql, tuple(conditions.values()))
        else:
            self.cursor.execute(sql)
        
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


    def close(self) -> None:
        """
        Close the database connection
        """
        self.cursor.close()
        self.conn.close()