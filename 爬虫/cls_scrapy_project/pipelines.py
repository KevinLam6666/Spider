import json
from itemadapter import ItemAdapter


class TelegraphDedupPipeline:
    """Drop duplicated telegraph entries by id."""

    def __init__(self):
        self.ids_seen = set()

    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        item_id = adapter.get("id")
        if item_id in self.ids_seen:
            spider.logger.debug(f"Skip duplicate telegraph: {item_id}")
            return None

        self.ids_seen.add(item_id)
        return item


class TelegraphJsonPipeline:
    """Persist telegraphs for the requested date as JSON."""

    def open_spider(self, spider):
        target_date = getattr(spider, "target_date", None)
        date_str = target_date.isoformat() if target_date else "unknown_date"
        self.output_file = f"telegraphs_{date_str}.json"
        self.items = []
        spider.logger.info(f"Writing telegraphs to {self.output_file}")

    def close_spider(self, spider):
        with open(self.output_file, "w", encoding="utf-8") as f:
            json.dump(self.items, f, ensure_ascii=False, indent=2)
        spider.logger.info(f"Saved {len(self.items)} telegraphs to {self.output_file}")

    def process_item(self, item, spider):
        if item is None:
            return None
        self.items.append(dict(item))
        return item
