from typing import List, Optional
from src.models.item_model import Item, ItemModel
from src.models.db import initialize_database


class ItemController:
    def __init__(self):
        initialize_database()
        # seed sample data on first run if table empty
        self._seed_if_empty()

    def create_item(self, title: str, description: str, category: str, priority: int, due_date: str) -> int:
        item = Item(None, title, description, category, priority, due_date)
        return ItemModel.create(item)

    def list_items(self) -> List[Item]:
        return ItemModel.list_all()

    def get_item(self, item_id: int) -> Optional[Item]:
        return ItemModel.get(item_id)

    def update_item(self, item_id: int, title: str, description: str, category: str, priority: int, due_date: str) -> None:
        item = Item(item_id, title, description, category, priority, due_date)
        ItemModel.update(item)

    def delete_item(self, item_id: int) -> None:
        ItemModel.delete(item_id)

    def _seed_if_empty(self):
        items = ItemModel.list_all()
        if not items:
            samples = [
                Item(None, "Buy groceries", "Milk, eggs, bread", "Personal", 2, "2026-05-10"),
                Item(None, "Finish report", "Complete mini project report", "Work", 3, "2026-05-07"),
                Item(None, "Read chapter 4", "Study for class", "Study", 1, "2026-05-09"),
            ]
            for s in samples:
                ItemModel.create(s)
