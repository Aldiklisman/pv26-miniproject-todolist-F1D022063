from dataclasses import dataclass
from typing import Optional, List
from .db import get_connection


@dataclass
class Item:
    id: Optional[int]
    title: str
    description: str
    category: str
    priority: int
    due_date: str


class ItemModel:
    @staticmethod
    def create(item: Item) -> int:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO items (title, description, category, priority, due_date) VALUES (?, ?, ?, ?, ?)",
            (item.title, item.description, item.category, item.priority, item.due_date),
        )
        conn.commit()
        item_id = cur.lastrowid
        conn.close()
        return item_id

    @staticmethod
    def list_all() -> List[Item]:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT id, title, description, category, priority, due_date FROM items ORDER BY id DESC")
        rows = cur.fetchall()
        conn.close()
        return [Item(r["id"], r["title"], r["description"], r["category"], r["priority"], r["due_date"]) for r in rows]

    @staticmethod
    def get(item_id: int) -> Optional[Item]:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT id, title, description, category, priority, due_date FROM items WHERE id = ?", (item_id,))
        r = cur.fetchone()
        conn.close()
        if not r:
            return None
        return Item(r["id"], r["title"], r["description"], r["category"], r["priority"], r["due_date"])

    @staticmethod
    def update(item: Item) -> None:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "UPDATE items SET title = ?, description = ?, category = ?, priority = ?, due_date = ? WHERE id = ?",
            (item.title, item.description, item.category, item.priority, item.due_date, item.id),
        )
        conn.commit()
        conn.close()

    @staticmethod
    def delete(item_id: int) -> None:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM items WHERE id = ?", (item_id,))
        conn.commit()
        conn.close()
