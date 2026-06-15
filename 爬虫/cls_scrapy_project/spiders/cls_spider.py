import json
from datetime import datetime, time as dt_time, date
from typing import Dict, Iterable, List, Optional
from urllib.parse import urlencode

import scrapy

from ..items import TelegraphItem
from ..signature import SignGenerator


class ClsTelegraphSpider(scrapy.Spider):
    name = "cls_spider"
    allowed_domains = ["cls.cn"]

    @classmethod
    def from_crawler(cls, crawler, *args, **kwargs):
        instance = super().from_crawler(crawler, *args, **kwargs)
        instance.settings = crawler.settings
        instance._init_runtime()
        return instance

    def __init__(self, target_date: Optional[str] = None, cookie_string: Optional[str] = None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # defer settings-dependent init to _init_runtime
        self._initial_target_date = target_date
        self._initial_cookie_string = cookie_string

    def _init_runtime(self) -> None:
        target_date = self._initial_target_date or self.settings.get("TARGET_DATE")
        cookie_string = self._initial_cookie_string or self.settings.get("TELEGRAPH_COOKIES", "")
        self.target_date: date = self._resolve_target_date(target_date)
        self.day_start_ts = int(datetime.combine(self.target_date, dt_time.min).timestamp())
        self.day_end_ts = int(datetime.combine(self.target_date, dt_time(23, 59, 59)).timestamp())
        self.current_last_time = self.day_end_ts
        self.page_index = 1

        self.base_payload = {
            "keyword": "",
            "category": "",
            "os": "web",
            "sv": "8.4.6",
            "app": "CailianpressWeb",
        }
        self.sign_params = {
            "os": "web",
            "sv": "8.4.6",
            "app": "CailianpressWeb",
        }
        self.headers = {
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "Content-Type": "application/json;charset=UTF-8",
            "Origin": "https://www.cls.cn",
            "Pragma": "no-cache",
            "Referer": "https://www.cls.cn/telegraph",
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": "same-origin",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0",
            "sec-ch-ua": '"Microsoft Edge";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Windows"',
        }
        self.cookies = self._parse_cookie_string(cookie_string)

        self.sign_generator = SignGenerator()

    def start_requests(self) -> Iterable[scrapy.Request]:
        self.logger.info(f"Collecting telegraphs for {self.target_date.isoformat()}")
        self.logger.debug(f"Day window: {self.day_start_ts} - {self.day_end_ts}")
        request = self._build_request(self.current_last_time, self.page_index)
        if request:
            yield request

    def _build_request(self, last_time: int, page: int) -> Optional[scrapy.Request]:
        payload = dict(self.base_payload)
        payload["lastTime"] = int(last_time)

        try:
            sign = self.sign_generator.compute(self.sign_params)
        except Exception as exc:
            self.logger.error(f"Sign generation failed on page {page}: {exc}")
            return None

        self.logger.debug(f"Request page={page}, last_time={last_time}, sign={sign}")
        query_params = {
            "app": self.base_payload["app"],
            "os": self.base_payload["os"],
            "sv": self.base_payload["sv"],
            "sign": sign,
        }
        url = f"https://www.cls.cn/api/csw?{urlencode(query_params)}"

        return scrapy.Request(
            url=url,
            method="POST",
            body=json.dumps(payload, ensure_ascii=False),
            headers=self.headers,
            cookies=self.cookies,
            callback=self.parse_page,
            meta={"page": page, "last_time": last_time},
            dont_filter=True,
        )

    def parse_page(self, response: scrapy.http.Response, **_) -> Iterable[scrapy.Item]:
        page = response.meta.get("page")
        try:
            data = json.loads(response.text)
        except json.JSONDecodeError:
            self.logger.error(f"Invalid JSON on page {page}")
            return

        self.logger.debug(f"Raw response text (first 500 chars): {response.text[:500]}")
        entries = self._extract_entries(data)
        if not entries:
            self.logger.info(f"Page {page} returned no entries, stopping.")
            return

        self.logger.debug(f"Page {page} returned {len(entries)} raw entries")
        within_day = [entry for entry in entries if self._is_target_date_entry(entry)]
        self.logger.debug(f"Page {page} entries within target date: {len(within_day)}")
        for entry in within_day:
            item = self._build_item(entry)
            if item:
                yield item

        next_last_time = self._extract_next_last_time(entries)
        if next_last_time is None:
            self.logger.info(f"No next last_time on page {page}, stopping.")
            return

        if next_last_time < self.day_start_ts:
            self.logger.info(f"Reached earlier than {self.target_date.isoformat()}, stopping.")
            return

        self.page_index += 1
        next_request = self._build_request(next_last_time, self.page_index)
        if next_request:
            yield next_request

    def _extract_entries(self, data: Dict) -> List[Dict]:
        if not isinstance(data, dict):
            return []
        if isinstance(data.get("list"), list):
            return data["list"]
        if isinstance(data.get("data"), dict) and isinstance(data["data"].get("list"), list):
            return data["data"]["list"]
        return []

    def _extract_next_last_time(self, entries: List[Dict]) -> Optional[int]:
        ctimes = [
            int(entry.get("ctime"))
            for entry in entries
            if isinstance(entry, dict) and isinstance(entry.get("ctime"), (int, float, str)) and str(entry.get("ctime")).isdigit()
        ]
        if not ctimes:
            return None
        return min(ctimes) - 1

    def _is_target_date_entry(self, entry: Dict) -> bool:
        if not isinstance(entry, dict):
            return False
        try:
            ctime_value = int(entry.get("ctime", 0))
        except (TypeError, ValueError):
            return False
        return self.day_start_ts <= ctime_value <= self.day_end_ts

    def _build_item(self, entry: Dict) -> Optional[TelegraphItem]:
        try:
            ctime_value = int(entry.get("ctime", 0))
        except (TypeError, ValueError):
            return None

        item = TelegraphItem()
        item["id"] = entry.get("id")
        item["category"] = entry.get("category", "")
        item["title"] = entry.get("title", "")
        item["type"] = entry.get("type", 0)
        item["ctime"] = ctime_value
        item["ctime_str"] = datetime.fromtimestamp(ctime_value).strftime("%Y-%m-%d %H:%M:%S") if ctime_value else ""
        item["content"] = entry.get("content", "")
        item["recommend"] = entry.get("recommend", 0)
        item["author"] = entry.get("author", "")
        item["img"] = entry.get("img", "")
        item["crawl_time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        item["target_date"] = self.target_date.isoformat()
        return item

    @staticmethod
    def _parse_cookie_string(cookie_string: str) -> Dict[str, str]:
        if not cookie_string:
            return {}
        cookies = {}
        pairs = [part.strip() for part in cookie_string.split(";") if part.strip()]
        for pair in pairs:
            if "=" in pair:
                name, value = pair.split("=", 1)
                cookies[name.strip()] = value.strip()
        return cookies

    @staticmethod
    def _resolve_target_date(raw: Optional[str]) -> date:
        if raw:
            return datetime.strptime(raw, "%Y-%m-%d").date()
        return datetime.now().date()
