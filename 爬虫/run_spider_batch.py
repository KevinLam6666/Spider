#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import subprocess
from pathlib import Path
from datetime import datetime, timedelta

# Cookies 设置
COOKIE_STRING = "HWWAFSESID=4d20ca0d426a202d72;Hm_lpvt_fa5455bb5e9f0f260c32a1d45603ba3e=1765868917;vipNotificationState=on;tfstk=gVYqdN6Rzq3qHNkHTBbZznVW6GbxhNhSdR81s1A965XcorwgITJO5rOiHhJy9p76cEs17CvAoGKfCt6N7CpENvgIRIdAWGDId2iBvyjCosqGSPcGr6CsNsfFY_ccWNDIFUHMLCQ93jbZfIAoa11TIPvGjT2le1ZcIdbiaQXRE1V0SOAlZ1fgmNbMIQcP6TXGSivMZb5OEODFoKpTd6jmw3riP7qoLBBHiTzg8WCfmyT_frz2zsS2MTBr1fTPgiWhbL4NsEvWsETA2vyhWQteQhvtAuQ2snbcOI34zwADVF5W5fZNnKLyZUjzTy7wmK-Gv3uLvijN33Yc454MwN-cYhJq3oBDcLSdZgVZJ_9CEILD4fekip6Vo_jS-XRlj3TAvEMuuwxpGZtMBDZRuCxczgkuB_0ifFK4IlScw_WIabuU2EkYVVbCrlEOqMfPdjIgXlIcw_WIabrTXiada9G0S;Hm_lvt_fa5455bb5e9f0f260c32a1d45603ba3e=1765868018;HWWAFSESTIME=1765868014685;hasTelegraphNotification=on;hasTelegraphRemind=on;hasTelegraphSound=on;HMACCOUNT=E0B31916854FB3F2"

# 目录设置
PROJECT_ROOT = Path(__file__).resolve().parent
LOG_DIR = PROJECT_ROOT / "logs"
DATA_DIR = PROJECT_ROOT / "News Data"

LOG_DIR.mkdir(exist_ok=True)
DATA_DIR.mkdir(exist_ok=True)

def run_spider(target_date: str, cookie_string: str) -> int:
    """Run spider for a single date using shell=True to avoid parsing issues."""
    log_file = LOG_DIR / f"telegraph_{target_date}.log"
    output_file = DATA_DIR / f"news_{target_date}.json"

    command = (
        f'scrapy crawl cls_spider '
        f'-s TARGET_DATE={target_date} '
        f'-s LOG_LEVEL=DEBUG '
        f'-s LOG_FILE={log_file} '
        f'-s TELEGRAPH_COOKIES="{cookie_string}" '
        f'-o {output_file} -t json'
    )

    result = subprocess.run(command, shell=True, text=True)
    return result.returncode

if __name__ == "__main__":
    # 指定日期区间
    start_date_str = "2025-01-01"
    end_date_str = "2025-12-17"

    start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
    end_date = datetime.strptime(end_date_str, "%Y-%m-%d")

    current_date = start_date
    while current_date <= end_date:
        date_str = current_date.strftime("%Y-%m-%d")
        print(f"Starting spider for {date_str}...")
        code = run_spider(date_str, COOKIE_STRING)
        if code == 0:
            print(f"Spider for {date_str} finished successfully.")
        else:
            print(f"Spider for {date_str} exited with code {code}.")
        current_date += timedelta(days=1)
