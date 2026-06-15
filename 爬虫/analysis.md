## 需求

获取 https://www.cls.cn/telegraph 财联社电报界面历史上某一天所有的电报,保存结构为json

## 请求与响应

- 请求

curl 'https://www.cls.cn/api/csw?app=CailianpressWeb&os=web&sv=8.4.6&sign=9f8797a1f4de66c2370f7a03990d2737' \
  -H 'Accept: application/json, text/plain, */*' \
  -H 'Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6' \
  -H 'Cache-Control: no-cache' \
  -H 'Connection: keep-alive' \
  -H 'Content-Type: application/json;charset=UTF-8' \
  -b 'HWWAFSESID=4d20ca0d426a202d72; HWWAFSESTIME=1765868014685; hasTelegraphNotification=on; hasTelegraphRemind=on; hasTelegraphSound=on; vipNotificationState=on; Hm_lvt_fa5455bb5e9f0f260c32a1d45603ba3e=1765868018; HMACCOUNT=E0B31916854FB3F2; Hm_lpvt_fa5455bb5e9f0f260c32a1d45603ba3e=1765868917; tfstk=gccoIcTmNYy7zlj2sMPWUlvYdJpYF7NQ3DCLvWEe3orf2gC-8kYn8oh8p7rdtemtfyL79XQShc3Nwbp796V7OW-9XCdty4NQTFe_uzj5gzaH9_5zY7N2IpCeMCdtP45Z_o-p6YFfNCr0YWyz4Zz4cPSFzD5P3E4Q0kPEYJRVuPaFT_PUzE04cyPU8uoUgE4L0kPUTDuqhxWQj0itgHUVEPHjbNh4r8qZzuu-zj5gLTg0mlqmZzcTR4WCT6l0r8c0roz378HE5RG-aBfbwVD4gP3WZsVZzPm8DcRNiSuxuDeshH1Thmc3LbyP8ErqZmc7a0pFscVoxRlznw5KS4rzirlwJOZxiunEZ-8OsJFq6RPrHKt8p74iYbil-6oZkVh7hXxG0kM85SztPQf0_4zF4RWVQhA5Or8Kg96QUra0XIgBvc_WECE2oEXgA8zbzlLDo96Cf65TXEYcITwzlzkA.' \
  -H 'Origin: https://www.cls.cn' \
  -H 'Pragma: no-cache' \
  -H 'Referer: https://www.cls.cn/telegraph' \
  -H 'Sec-Fetch-Dest: empty' \
  -H 'Sec-Fetch-Mode: cors' \
  -H 'Sec-Fetch-Site: same-origin' \
  -H 'User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0' \
  -H 'sec-ch-ua: "Microsoft Edge";v="143", "Chromium";v="143", "Not A(Brand";v="24"' \
  -H 'sec-ch-ua-mobile: ?0' \
  -H 'sec-ch-ua-platform: "Windows"' \
  --data-raw '{"lastTime":1759420799,"keyword":"","category":"","os":"web","sv":"8.4.6","app":"CailianpressWeb"}'

- 响应

{
    "total": 1396343,
    "list": [
        {
            "id": 2161940,
            "category": "all",
            "title": "财联社10月2日电，现货黄金持续回落，跌破3820美元/盎司，日内跌近1.2%。",
            "type": -1,
            "ctime": 1759419611,
            "content": "财联社10月2日电，现货黄金持续回落，跌破3820美元/盎司，日内跌近1.2%。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161939,
            "category": "all",
            "title": "欧洲主要股指普遍收涨",
            "type": -1,
            "ctime": 1759419452,
            "content": "【欧洲主要股指普遍收涨】财联社10月2日电，欧洲主要股指普遍收涨，欧洲斯托克50指数涨1.18%，英国富时100指数跌0.23%，德国DAX30指数涨1.2%，法国CAC40指数涨1.13%。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161938,
            "category": "all",
            "title": "财联社10月2日电，巴西全国汽车经销商联合会（FENABRAVE）将2025年汽车销量预期下调至增长2.6%。",
            "type": -1,
            "ctime": 1759419051,
            "content": "财联社10月2日电，巴西全国汽车经销商联合会（FENABRAVE）将2025年汽车销量预期下调至增长2.6%。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161937,
            "category": "all",
            "title": "财联社10月2日电，加拿大温哥华9月基准房价同比下降3.2%，9月温哥华住房销售同比增长1.2%。",
            "type": -1,
            "ctime": 1759418883,
            "content": "财联社10月2日电，加拿大温哥华9月基准房价同比下降3.2%，9月温哥华住房销售同比增长1.2%。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161936,
            "category": "all",
            "title": "财联社10月2日电，西南航空将于2026年上半年开通飞往阿拉斯加州安克雷奇的航线。",
            "type": -1,
            "ctime": 1759418616,
            "content": "财联社10月2日电，西南航空将于2026年上半年开通飞往阿拉斯加州安克雷奇的航线。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161935,
            "category": "all",
            "title": "财联社10月2日电，美股无人机概念股大涨，Ondas Holdings大涨近16%，近期获得500架无人机订单；Draganfly涨超8%，Joby Aviation涨近7%，Red Cat Hold",
            "type": -1,
            "ctime": 1759418137,
            "content": "财联社10月2日电，美股无人机概念股大涨，Ondas Holdings大涨近16%，近期获得500架无人机订单；Draganfly涨超8%，Joby Aviation涨近7%，Red Cat Holdings涨近5%。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161934,
            "category": "all",
            "title": "埃及央行宣布降息100个基点",
            "type": -1,
            "ctime": 1759417709,
            "content": "【埃及央行宣布降息100个基点】财联社10月3日电，埃及中央银行货币政策委员会当天决定，将基准利率下调100个基点，调整后的隔夜存贷款利率分别为21%和22%。这是埃及央行自今年年初以来连续第四次降息。埃及央行称，此次降息幅度符合预期。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161933,
            "category": "all",
            "title": "财联社10月2日电，美联储洛根表示，预测政策路径的正常化进程将稍显缓慢；预计失业率将小幅上升，但不会太高。",
            "type": -1,
            "ctime": 1759417053,
            "content": "财联社10月2日电，美联储洛根表示，预测政策路径的正常化进程将稍显缓慢；预计失业率将小幅上升，但不会太高。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161932,
            "category": "all",
            "title": "财联社10月2日电，现货钯金日内跌幅达4%，报1200.25美元/盎司。",
            "type": -1,
            "ctime": 1759416984,
            "content": "财联社10月2日电，现货钯金日内跌幅达4%，报1200.25美元/盎司。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161930,
            "category": "all",
            "title": "财联社10月2日电，现货黄金日内跌幅扩大至1%，报3826.89美元/盎司。",
            "type": -1,
            "ctime": 1759416879,
            "content": "财联社10月2日电，现货黄金日内跌幅扩大至1%，报3826.89美元/盎司。",
            "recommend": 0,
            "author": "",
            "img": ""
        }
    ]
}

- 请求

curl 'https://www.cls.cn/api/csw?app=CailianpressWeb&os=web&sv=8.4.6&sign=9f8797a1f4de66c2370f7a03990d2737' \
  -H 'Accept: application/json, text/plain, */*' \
  -H 'Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6' \
  -H 'Cache-Control: no-cache' \
  -H 'Connection: keep-alive' \
  -H 'Content-Type: application/json;charset=UTF-8' \
  -b 'HWWAFSESID=4d20ca0d426a202d72; HWWAFSESTIME=1765868014685; hasTelegraphNotification=on; hasTelegraphRemind=on; hasTelegraphSound=on; vipNotificationState=on; Hm_lvt_fa5455bb5e9f0f260c32a1d45603ba3e=1765868018; HMACCOUNT=E0B31916854FB3F2; Hm_lpvt_fa5455bb5e9f0f260c32a1d45603ba3e=1765868917; tfstk=g7eEIdgtQ9BEtx700oDPQWx_2bDKhY7fU8gSquqoA20HdpTu_z4MdbbLVPoulPVQRb1Lq3kLCW9SRwHzqrMPlZ6fhkEKwYbflsZvnpMmmH0kPb0MSYiygmuk5kEKehUTeAX7vTyS3mlnEzDiSDnmEDmHKG-i2V0oEY4lbfmIxL0or2qMIVnoE44othjZVVmnEY4ujGo-h94LyEimtGFwZOtGzQlnok0wEK-xvXv4JQ9Xhsmttq0xnLm_QDlEok2cUTjijRwZGft5MAqY1ymZ3OOnnlPuuS4RGCHUqW4-_yQ9_VNgpu0oT3v4bor3iA25qnhaS0lmEf-kElkKzryEntYZX5qQZJUe4LmLd-GrkfSkebMghjV083IYjvmuyje5kp33qoeYGxW6txqaZrPP4RY-jTf7eW8kaXmtbqsNbtRTLwd1ExMMwQhBWcufxMAJwXm9FBybhQd-OKnZlMvl.' \
  -H 'Origin: https://www.cls.cn' \
  -H 'Pragma: no-cache' \
  -H 'Referer: https://www.cls.cn/telegraph' \
  -H 'Sec-Fetch-Dest: empty' \
  -H 'Sec-Fetch-Mode: cors' \
  -H 'Sec-Fetch-Site: same-origin' \
  -H 'User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0' \
  -H 'sec-ch-ua: "Microsoft Edge";v="143", "Chromium";v="143", "Not A(Brand";v="24"' \
  -H 'sec-ch-ua-mobile: ?0' \
  -H 'sec-ch-ua-platform: "Windows"' \
  --data-raw '{"lastTime":1759416879,"keyword":"","category":"","os":"web","sv":"8.4.6","app":"CailianpressWeb"}'

- 响应

{
    "total": 1396343,
    "list": [
        {
            "id": 2161929,
            "category": "all",
            "title": "财联社10月2日电，COMEX白银期货大跌4%，报45.78美元/盎司；现货白银日内跌2.77%，下破46美元/盎司。",
            "type": -1,
            "ctime": 1759416877,
            "content": "财联社10月2日电，COMEX白银期货大跌4%，报45.78美元/盎司；现货白银日内跌2.77%，下破46美元/盎司。",
            "recommend": 1,
            "author": "",
            "img": ""
        },
        {
            "id": 2161928,
            "category": "all",
            "title": "财联社10月2日电，美国天然气期货涨幅达3%，报3.581美元/百万英热。",
            "type": -1,
            "ctime": 1759416298,
            "content": "财联社10月2日电，美国天然气期货涨幅达3%，报3.581美元/百万英热。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161927,
            "category": "all",
            "title": "财联社10月2日电，现货白银日内跌幅扩大至2%，报46.34美元/盎司。",
            "type": -1,
            "ctime": 1759416291,
            "content": "财联社10月2日电，现货白银日内跌幅扩大至2%，报46.34美元/盎司。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161926,
            "category": "all",
            "title": "财联社10月2日电，意大利埃尼集团同意在莫桑比克建造价值72亿美元的液化天然气出口工厂。",
            "type": -1,
            "ctime": 1759416147,
            "content": "财联社10月2日电，意大利埃尼集团同意在莫桑比克建造价值72亿美元的液化天然气出口工厂。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161925,
            "category": "all",
            "title": "财联社10月2日电，现货黄金短线跳水，失守3850美元/盎司。",
            "type": -1,
            "ctime": 1759415942,
            "content": "财联社10月2日电，现货黄金短线跳水，失守3850美元/盎司。",
            "recommend": 1,
            "author": "",
            "img": "https://img.cls.cn/images/20251002/Q8ePyQ8Sl5_1190x912.png"
        },
        {
            "id": 2161924,
            "category": "all",
            "title": "财联社10月2日电，美股量子计算概念股涨势不止，RGTI飙升至20%，QBTS大涨超12%，IONQ涨超8%，QUBT、ARQQ涨超6%。",
            "type": -1,
            "ctime": 1759415746,
            "content": "财联社10月2日电，美股量子计算概念股涨势不止，RGTI飙升至20%，QBTS大涨超12%，IONQ涨超8%，QUBT、ARQQ涨超6%。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161923,
            "category": "all",
            "title": "财联社10月2日电，现货白银短线下挫，现跌超1%，现报46.82美元/盎司，此前一度涨超1%。",
            "type": -1,
            "ctime": 1759415625,
            "content": "财联社10月2日电，现货白银短线下挫，现跌超1%，现报46.82美元/盎司，此前一度涨超1%。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161922,
            "category": "all",
            "title": "财联社10月2日电，美国上周EIA天然气库存增加530亿立方英尺，预期为增加680亿立方英尺，前值为增加750亿立方英尺。",
            "type": -1,
            "ctime": 1759415462,
            "content": "财联社10月2日电，美国上周EIA天然气库存增加530亿立方英尺，预期为增加680亿立方英尺，前值为增加750亿立方英尺。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161921,
            "category": "all",
            "title": "财联社10月2日电，白宫新闻秘书莱维特称，美国政府停摆导致的裁员人数可能达数千人。",
            "type": -1,
            "ctime": 1759415089,
            "content": "财联社10月2日电，白宫新闻秘书莱维特称，美国政府停摆导致的裁员人数可能达数千人。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161920,
            "category": "all",
            "title": "财联社10月2日电，费城半导体指数盘中涨1.7%，再创历史新高。",
            "type": -1,
            "ctime": 1759414745,
            "content": "财联社10月2日电，费城半导体指数盘中涨1.7%，再创历史新高。",
            "recommend": 1,
            "author": "",
            "img": ""
        }
    ]
}

- 请求

curl 'https://www.cls.cn/api/csw?app=CailianpressWeb&os=web&sv=8.4.6&sign=9f8797a1f4de66c2370f7a03990d2737' \
  -H 'Accept: application/json, text/plain, */*' \
  -H 'Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6' \
  -H 'Cache-Control: no-cache' \
  -H 'Connection: keep-alive' \
  -H 'Content-Type: application/json;charset=UTF-8' \
  -b 'HWWAFSESID=4d20ca0d426a202d72; HWWAFSESTIME=1765868014685; hasTelegraphNotification=on; hasTelegraphRemind=on; hasTelegraphSound=on; vipNotificationState=on; Hm_lvt_fa5455bb5e9f0f260c32a1d45603ba3e=1765868018; HMACCOUNT=E0B31916854FB3F2; Hm_lpvt_fa5455bb5e9f0f260c32a1d45603ba3e=1765868917; tfstk=gMBSIS9pN40WHMr8J4rqlu1RiM9CAoyZRDtdjMHrvLp-J2I9uTJezMLCOEIOaprlUBpCxaQBtuYeJe_Fv_r4QRSlqpvpRPyaQQfgbC_SpbpLvnKebo-JfCtY2pvL7rW0JNsHKaZRNnsRDotex2HdJQexkEx-wppdJiEXoHo-JeppDEKHfpLdJpEXHh8v2pdRJiEXxELKhZuwAk85Vlu6wpXuPysylvHdhnUH7gwxwFXyV4YGVEN0StMMNFIJlvUWH33JREXTuSscM_Qymww_lpbc9wKCkqUeZMCfl3_z52YFEgWBzgN8ki9vPad5GlhkciW5A6db28IXFUONpZnIwL1dr9OlNDqGDLQcsFA8irxfUORBSIgYyiSXyC1CzrDpz1sAlCWquAJho6QpAZ354mDw5pEtOmOidnTacoGntUkhkk5q2I3XwnxmboZj_XAJmnTNLoGxtQKDmjrbcf5l.' \
  -H 'Origin: https://www.cls.cn' \
  -H 'Pragma: no-cache' \
  -H 'Referer: https://www.cls.cn/telegraph' \
  -H 'Sec-Fetch-Dest: empty' \
  -H 'Sec-Fetch-Mode: cors' \
  -H 'Sec-Fetch-Site: same-origin' \
  -H 'User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0' \
  -H 'sec-ch-ua: "Microsoft Edge";v="143", "Chromium";v="143", "Not A(Brand";v="24"' \
  -H 'sec-ch-ua-mobile: ?0' \
  -H 'sec-ch-ua-platform: "Windows"' \
  --data-raw '{"lastTime":1759414745,"keyword":"","category":"","os":"web","sv":"8.4.6","app":"CailianpressWeb"}'

- 响应

{
    "total": 1396343,
    "list": [
        {
            "id": 2161919,
            "category": "all",
            "title": "财联社10月2日电，西方石油股价跌幅扩大至5.3%，创7月15日以来最大跌幅。",
            "type": -1,
            "ctime": 1759414544,
            "content": "财联社10月2日电，西方石油股价跌幅扩大至5.3%，创7月15日以来最大跌幅。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161917,
            "category": "all",
            "title": "财联社10月2日电，烟草巨头菲利普莫里斯国际向其位于美国北卡罗来纳州威尔逊的工厂投资3700万美元。",
            "type": -1,
            "ctime": 1759414164,
            "content": "财联社10月2日电，烟草巨头菲利普莫里斯国际向其位于美国北卡罗来纳州威尔逊的工厂投资3700万美元。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161916,
            "category": "all",
            "title": "财联社10月2日电，芝商所集团（CME）宣布，将于2026年提供24/7全天候加密货币期货和期权交易。",
            "type": -1,
            "ctime": 1759413870,
            "content": "财联社10月2日电，芝商所集团（CME）宣布，将于2026年提供24/7全天候加密货币期货和期权交易。",
            "recommend": 1,
            "author": "",
            "img": ""
        },
        {
            "id": 2161915,
            "category": "all",
            "title": "财联社10月2日电，西方石油短线下挫，现跌超4%。",
            "type": -1,
            "ctime": 1759413769,
            "content": "财联社10月2日电，西方石油短线下挫，现跌超4%。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161914,
            "category": "all",
            "title": "财联社10月2日电，美国银行将贝莱德目标价从1224美元上调至1396美元。",
            "type": -1,
            "ctime": 1759413554,
            "content": "财联社10月2日电，美国银行将贝莱德目标价从1224美元上调至1396美元。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161913,
            "category": "all",
            "title": "比利时外交部召见以色列大使 调查以军拦截加沙援助船队事件",
            "type": -1,
            "ctime": 1759413367,
            "content": "【比利时外交部召见以色列大使 调查以军拦截加沙援助船队事件】财联社10月2日电，据央视新闻，当地时间10月2日，比利时外交部召见以色列驻比利时大使，就以军拦截加沙援助船队一事进行调查。援助船队组织方当天透露，日前被以军强行拦截的加沙援助船队“全球坚韧船队”船上载有包括比利时公民在内的国际志愿者。连日来，比利时多地爆发示威活动，抗议以军强行拦截加沙援助船队的行为，并呼吁比利时政府采取更强硬的外交手段。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161912,
            "category": "all",
            "title": "财联社10月2日电，美股加密货币概念股走强，Coinbase涨超6%，Circle涨超5%，Strategy涨超4%。",
            "type": -1,
            "ctime": 1759413279,
            "content": "财联社10月2日电，美股加密货币概念股走强，Coinbase涨超6%，Circle涨超5%，Strategy涨超4%。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161911,
            "category": "all",
            "title": "财联社10月2日电，纳斯达克中国金龙指数涨幅扩大至2%。",
            "type": -1,
            "ctime": 1759412850,
            "content": "财联社10月2日电，纳斯达克中国金龙指数涨幅扩大至2%。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161910,
            "category": "all",
            "title": "财联社10月2日电，特斯拉短线下挫转跌，此前一度涨2%。",
            "type": -1,
            "ctime": 1759412777,
            "content": "财联社10月2日电，特斯拉短线下挫转跌，此前一度涨2%。",
            "recommend": 0,
            "author": "",
            "img": ""
        },
        {
            "id": 2161909,
            "category": "all",
            "title": "财联社10月2日电，纳斯达克中国金龙指数开盘迅速拉升，涨1.8%。万国数据涨超6%，百度、阿里巴巴涨超4%，金山云涨超3%；名创优品跌超3%。",
            "type": -1,
            "ctime": 1759412500,
            "content": "财联社10月2日电，纳斯达克中国金龙指数开盘迅速拉升，涨1.8%。万国数据涨超6%，百度、阿里巴巴涨超4%，金山云涨超3%；名创优品跌超3%。",
            "recommend": 0,
            "author": "",
            "img": ""
        }
    ]
}