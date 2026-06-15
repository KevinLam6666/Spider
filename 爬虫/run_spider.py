#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import subprocess
from pathlib import Path

# Set the target date and cookies here.
TARGET_DATE = "2021-01-01"  # YYYY-MM-DD
COOKIE_STRING = "HWWAFSESID=4d20ca0d426a202d72;Hm_lpvt_fa5455bb5e9f0f260c32a1d45603ba3e=1765868917;vipNotificationState=on;tfstk=gVYqdN6Rzq3qHNkHTBbZznVW6GbxhNhSdR81s1A965XcorwgITJO5rOiHhJy9p76cEs17CvAoGKfCt6N7CpENvgIRIdAWGDId2iBvyjCosqGSPcGr6CsNsfFY_ccWNDIFUHMLCQ93jbZfIAoa11TIPvGjT2le1ZcIdbiaQXRE1V0SOAlZ1fgmNbMIQcP6TXGSivMZb5OEODFoKpTd6jmw3riP7qoLBBHiTzg8WCfmyT_frz2zsS2MTBr1fTPgiWhbL4NsEvWsETA2vyhWQteQhvtAuQ2snbcOI34zwADVF5W5fZNnKLyZUjzTy7wmK-Gv3uLvijN33Yc454MwN-cYhJq3oBDcLSdZgVZJ_9CEILD4fekip6Vo_jS-XRlj3TAvEMuuwxpGZtMBDZRuCxczgkuB_0ifFK4IlScw_WIabuU2EkYVVbCrlEOqMfPdjIgXlIcw_WIabrTXiada9G0S;Hm_lvt_fa5455bb5e9f0f260c32a1d45603ba3e=1765868018;HWWAFSESTIME=1765868014685;hasTelegraphNotification=on;hasTelegraphRemind=on;hasTelegraphSound=on;HMACCOUNT=E0B31916854FB3F2"  # e.g. "key=value; key2=value2"

PROJECT_ROOT = Path(__file__).resolve().parent

def run_spider(target_date: str, cookie_string: str) -> int:
    """Run the telegraph spider for the target date."""
    os.chdir(PROJECT_ROOT)
    log_dir = PROJECT_ROOT / "logs"
    log_dir.mkdir(exist_ok=True)
    log_file = log_dir / f"telegraph_{target_date}.log"

    command = [
        "scrapy",
        "crawl",
        "cls_spider",
        "-s",
        f"TARGET_DATE={target_date}",
        "-s",
        "LOG_LEVEL=DEBUG",
        "-s",
        f"LOG_FILE={log_file}",
    ]
    if cookie_string:
        command += ["-s", f"TELEGRAPH_COOKIES={cookie_string}"]

    result = subprocess.run(command, text=True)
    return result.returncode


if __name__ == "__main__":
    code = run_spider(TARGET_DATE, COOKIE_STRING)
    if code == 0:
        print("Spider finished successfully.")
    else:
        print(f"Spider exited with code {code}.")
