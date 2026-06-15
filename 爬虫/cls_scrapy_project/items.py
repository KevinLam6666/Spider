# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class TelegraphItem(scrapy.Item):
    """Financial telegraph entry."""

    id = scrapy.Field()
    category = scrapy.Field()
    title = scrapy.Field()
    type = scrapy.Field()
    ctime = scrapy.Field()
    ctime_str = scrapy.Field()
    content = scrapy.Field()
    recommend = scrapy.Field()
    author = scrapy.Field()
    img = scrapy.Field()
    crawl_time = scrapy.Field()
    target_date = scrapy.Field()
