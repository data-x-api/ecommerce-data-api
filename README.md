# 电商数据 API · 商品数据采集接口：淘宝、京东、1688、闲鱼、亚马逊、eBay、Temu、Shopee 的商品、价格和评价

简体中文 | [English](README.en.md)

不用开店、不用开放平台资质，按关键词或商品编号取淘宝、京东、1688、闲鱼、亚马逊、eBay 等平台的公开商品、价格、规格和评价，用来比价、选品和盯竞品。63 个接口，一把 [DataXAPI](https://dataxapi.com/zh/?ref=gh-ecommerce-data-api) Key 都能调，按次付费，$0.0003 起，**出错不收费**。不用登录平台账号，不用 Cookie，不开浏览器。

[免费拿 Key：注册送 $0.10 试用，在这里最多 333 次，不用绑卡](https://dataxapi.com/zh/signin/?button=gh-ecommerce-data-api) · [全部接口文档](https://dataxapi.com/zh/apis/?ref=gh-ecommerce-data-api) · [一条命令接进 AI](#让-ai-直接用一条命令接好)。最低充 $10，余额不过期；支持支付宝、微信支付和银行卡。

## 能用来做什么

| 想做的事 | 用哪个接口 | 价格 | 教程 |
|---|---|---|---|
| 淘宝按关键词搜商品和价格 | [`taobao.products.search`](https://dataxapi.com/zh/apis/taobao/products/search/?ref=gh-ecommerce-data-api) | $0.03 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/price-monitoring-taobao-jd-1688-xianyu.md) |
| 京东按关键词搜商品和价格 | [`jd.products.search`](https://dataxapi.com/zh/apis/jd/products/search/?ref=gh-ecommerce-data-api) | $0.02 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/price-monitoring-taobao-jd-1688-xianyu.md) |
| 1688 找货源和批发价 | [`alibaba_1688.products.search`](https://dataxapi.com/zh/apis/alibaba_1688/products/search/?ref=gh-ecommerce-data-api) | $0.002 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/source-on-1688-and-check-amazon-prices.md) |
| 闲鱼二手行情 | [`xianyu.products.search`](https://dataxapi.com/zh/apis/xianyu/products/search/?ref=gh-ecommerce-data-api) | $0.02 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/price-monitoring-taobao-jd-1688-xianyu.md) |
| 亚马逊商品详情和评论 | [`amazon.products.get`](https://dataxapi.com/zh/apis/amazon/products/get/?ref=gh-ecommerce-data-api) | $0.003 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/export-amazon-reviews.md) |
| eBay 已经卖出的价格 | [`ebay.sold.list`](https://dataxapi.com/zh/apis/ebay/sold/list/?ref=gh-ecommerce-data-api) | $0.006 一次 |  |
| 抖音商城商品和销量 | [`douyin.shop.products.search`](https://dataxapi.com/zh/apis/douyin/shop/products/search/?ref=gh-ecommerce-data-api) | $0.025 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/douyin-product-sales-and-reviews.md) |

## 让 AI 直接用：一条命令接好

WorkBuddy、Claude Code、Codex、Cursor 都能这样接。[先注册](https://dataxapi.com/zh/signin/?button=gh-ecommerce-data-api)（免费试用，不用绑卡），电脑装好 Node.js 20 以上，把要接的客户端打开过一次再退出，然后在终端运行：

```bash
npx -y dataxapi@latest connect
```

核对浏览器里的验证码，点同意就接好了，不用复制 Key。它先备份原来的配置，只加 DataXAPI 这一项；想撤销，末尾加 `--undo`。重开客户端，直接说：

> 查一下“露营椅”在京东、1688 和闲鱼的价格，按平台列最低价和中位价

查接口和价格免费，可以让它先报价再取。别的客户端看[手动配置](#接进-aimcp)。

## 快速开始

1. [注册拿 Key](https://dataxapi.com/zh/signin/?button=gh-ecommerce-data-api)（`dx_` 开头），放进环境变量：`export DATAXAPI_API_KEY=dx_...`
2. 调一次接口：

```bash
# 1688 货源搜索：$0.002 一次
curl -G "https://api.dataxapi.com/v1/alibaba_1688/products/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'query=数据线'
```

用 Python 是这样：

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # DATAXAPI_API_KEY
result = dx.alibaba_1688.products.search(query="数据线")
for item in result["data"]["items"]:
    print(item)
print(result["meta"]["billing"]["amount"])
```

3. 或者跑 `examples/` 里的脚本。只用 Python 标准库（3.9 以上）；不加 `--yes` 只报价、不调用，加了才真跑，跑完告诉你实际花了多少：

| 脚本 | 做什么 | 先看要花多少 |
|---|---|---|
| [price_compare.py](examples/price_compare.py) | 同一个词查几个平台，按价格排好存成 CSV，打印每个平台的最低价和中位价 | `cd examples && python3 price_compare.py 蓝牙耳机 --site jd,alibaba_1688,xianyu` |
| [price_watch.py](examples/price_watch.py) | 按商品编号每天查京东、1688、闲鱼里固定的几件，和上一次比，写出涨跌（清单怎么写见 [教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/price-monitoring-taobao-jd-1688-xianyu.md)） | `cd examples && python3 price_watch.py watch.txt` |

## 真实返回长什么样

`price_compare.py` 在 2026-12-23 用“蓝牙耳机”跑的一次，四个平台各一页，一共 $0.072：

| 平台 | 商品数 | 最低价 | 中位价 |
|---|---:|---:|---:|
| 京东 | 20 | ¥38.8 | ¥198 |
| 1688 | 60 | ¥3 | ¥14.25 |
| 闲鱼 | 20 | ¥12 | ¥30.5 |
| 淘宝 | 19 | ¥11.9 | ¥99 |

1688 是批发价，闲鱼多是二手，不能直接当成同款比较；要比同一型号，用 `--must` 把标题限定到型号。表格里每件商品都带标题、链接和编号，拿编号就能接着查详情、规格和评价。

每个接口都是同一种结构：列表在 `data.items`，单个在 `data.item`，下一页用 `page.next_cursor`，这次扣了多少在 `meta.billing.amount`，平台不给的字段为 `null` 并在 `meta.unavailable` 里写明。

## 全部 63 个接口

### 淘宝

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [淘宝商品搜索](https://dataxapi.com/zh/apis/taobao/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜淘宝天猫商品，返回标题、人民币价格、图片、店铺名和商品号。 | $0.03 一次 | `taobao.products.search` |
| [淘宝店铺商品](https://dataxapi.com/zh/apis/taobao/sellers/products/list/?ref=gh-ecommerce-data-api) | 用店铺编号列出一家淘宝店在卖的商品，一次最多 20 个：标题、标价、图片和商品号。 | $0.015 一次 | `taobao.sellers.products.list` |

### 京东

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [京东商品搜索](https://dataxapi.com/zh/apis/jd/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜京东商品，一页 20 个，含价格、评价数、店铺和商品号，可翻页。 | $0.02 一次 | `jd.products.search` |
| [京东商品详情](https://dataxapi.com/zh/apis/jd/products/get/?ref=gh-ecommerce-data-api) | 用京东商品号查标题、现价、全部图片和店铺编号。 | $0.005 一次 | `jd.products.get` |
| [京东商品评价](https://dataxapi.com/zh/apis/jd/products/reviews/list/?ref=gh-ecommerce-data-api) | 用京东商品号翻页取买家评价：正文、星级和发表时间，一页最多 10 条。 | $0.02 一次 | `jd.products.reviews.list` |
| [京东商品规格价格与库存](https://dataxapi.com/zh/apis/jd/products/skus/list/?ref=gh-ecommerce-data-api) | 用京东商品号列出各个规格的名称、单价和有没有货。 | $0.025 一次 | `jd.products.skus.list` |

### 1688 和阿里巴巴国际站

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [1688 货源搜索](https://dataxapi.com/zh/apis/alibaba_1688/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜 1688 货源，一页最多 60 个，含人民币价格、店铺和货号，同一货号只出现一次，加 view=full 带起订量。 | $0.002 一次 | `alibaba_1688.products.search` |
| [阿里巴巴国际站商品搜索](https://dataxapi.com/zh/apis/alibaba/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜阿里巴巴国际站（Alibaba.com）货源，看报价、厂家和图片，一次最多 25 个，加 view=full 带起订量。 | $0.002 一次 | `alibaba.products.search` |
| [1688 商品详情](https://dataxapi.com/zh/apis/alibaba_1688/products/get/?ref=gh-ecommerce-data-api) | 用 1688 货号或链接查价格、图片、店铺和已售件数，加 view=full 带起订量、每个规格的单价和库存、发货地和运费。 | $0.005 一次 | `alibaba_1688.products.get` |
| [1688 以图搜货](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search/?ref=gh-ecommerce-data-api) | 用一张商品图的链接在 1688 找相似货源，返回最相近的 5 个：价格、店铺和货号，有起订量时加 view=full 查看。 | $0.015 一次 | `alibaba_1688.products.image.search` |
| [1688 商品评价](https://dataxapi.com/zh/apis/alibaba_1688/products/reviews/list/?ref=gh-ecommerce-data-api) | 用 1688 货号或链接取买家评价：正文、星级、购买的规格和发表时间。 | $0.015 一次 | `alibaba_1688.products.reviews.list` |
| [1688 源头工厂搜索](https://dataxapi.com/zh/apis/alibaba_1688/factories/search/?ref=gh-ecommerce-data-api) | 按产品关键词找源头工厂，返回店名、工厂会员号、所在地、主营和推广标记，每次一页约 20 家，保留原始顺序。 | $0.02 一次 | `alibaba_1688.factories.search` |
| [1688 工厂资质档案](https://dataxapi.com/zh/apis/alibaba_1688/factories/get/?ref=gh-ecommerce-data-api) | 用会员编号核对一家店的工厂标记、成立日、诚信通年限、员工、面积、产线设备、加工方式、年交易额档位和起订量。 | $0.003 一次 | `alibaba_1688.factories.get` |
| [1688 工厂在售商品](https://dataxapi.com/zh/apis/alibaba_1688/factories/products/list/?ref=gh-ecommerce-data-api) | 按工厂会员号取一页在售商品，约 20 件，带起订量、单位、阶梯价和图片，用 id 直接查 1688 商品详情。 | $0.015 一次 | `alibaba_1688.factories.products.list` |
| [阿里巴巴国际站商品详情](https://dataxapi.com/zh/apis/alibaba/products/get/?ref=gh-ecommerce-data-api) | 传国际站搜索返回的商品编号或链接，查阶梯价或规格选项、起订量、单位、币种、发货地、备货天数和图视频，报价不含目的地运费。 | $0.002 一次 | `alibaba.products.get` |

### 闲鱼和得物

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [闲鱼商品搜索](https://dataxapi.com/zh/apis/xianyu/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜闲鱼在卖的二手商品，一次 20 个，含标价、图片、商品号和链接。 | $0.02 一次 | `xianyu.products.search` |
| [得物商品价格](https://dataxapi.com/zh/apis/dewu/products/get/?ref=gh-ecommerce-data-api) | 用得物商品号查标题、图片和人民币起价，加 view=full 带整款最高价。 | $0.015 一次 | `dewu.products.get` |
| [闲鱼商品详情](https://dataxapi.com/zh/apis/xianyu/products/get/?ref=gh-ecommerce-data-api) | 用闲鱼商品号查标价、卖家写的描述和图片，加 view=full 带是否包邮。 | $0.015 一次 | `xianyu.products.get` |
| [闲鱼热搜词](https://dataxapi.com/zh/apis/xianyu/keywords/trending/?ref=gh-ecommerce-data-api) | 取闲鱼此刻的热搜词和名次，看二手市场上大家在找什么。 | $0.002 一次 | `xianyu.keywords.trending` |
| [闲鱼卖家在售商品](https://dataxapi.com/zh/apis/xianyu/sellers/products/list/?ref=gh-ecommerce-data-api) | 用卖家编号翻页列出一个闲鱼卖家挂着的商品：标题、标价和图片。 | $0.004 一次 | `xianyu.sellers.products.list` |

### 亚马逊

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [亚马逊商品详情](https://dataxapi.com/zh/apis/amazon/products/get/?ref=gh-ecommerce-data-api) | 用 ASIN 查亚马逊美国站一个商品的标题、描述、现价、币种和全部图片。 | $0.003 一次 | `amazon.products.get` |
| [亚马逊跟卖报价](https://dataxapi.com/zh/apis/amazon/products/offers/list/?ref=gh-ecommerce-data-api) | 用 ASIN 列出这个商品的各个卖家：卖家名、报价、币种和新旧成色，购物车卖家排在最前。 | $0.002 一次 | `amazon.products.offers.list` |
| [亚马逊商品评价](https://dataxapi.com/zh/apis/amazon/products/reviews/list/?ref=gh-ecommerce-data-api) | 用 ASIN 取亚马逊商品页上的买家评价：正文、星级和发表时间。 | $0.003 一次 | `amazon.products.reviews.list` |
| [亚马逊商品搜索](https://dataxapi.com/zh/apis/amazon/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜亚马逊美国站，一次返回一页最多 60 个商品的 ASIN、标题、主图和链接，加 view=full 带页面标价。 | $0.0003 一次 | `amazon.products.search` |
| [亚马逊库存查询](https://dataxapi.com/zh/apis/amazon/products/stock/get/?ref=gh-ecommerce-data-api) | 用 ASIN 查亚马逊商品现在至少能买到多少件，以及是否限购。 | $0.015 一次 | `amazon.products.stock.get` |
| [亚马逊热销榜（Best Sellers）](https://dataxapi.com/zh/apis/amazon/products/trending/?ref=gh-ecommerce-data-api) | 按类目取亚马逊美国站 Best Sellers 热销榜：商品、价格、评价数和图片，可翻页。 | $0.003 一次 | `amazon.products.trending` |
| [亚马逊搜索结果（含广告位和排名）](https://dataxapi.com/zh/apis/amazon/enhanced/products/search/?ref=gh-ecommerce-data-api) | 按关键词取亚马逊美国站搜索结果的排位：名次、是否广告、价格、星级和评价数，一次最多 250 个商品。 | $0.00594 一次 | `amazon.enhanced.products.search` |

### eBay、Walmart、Etsy

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [eBay 已售商品记录](https://dataxapi.com/zh/apis/ebay/sold/list/?ref=gh-ecommerce-data-api) | 按关键词查 eBay 已经成交的商品，一次最多 60 条，每条有成交价、币种和商品链接，加 view=full 还有成交时间、成色和是否议价成交。 | $0.006 一次 | `ebay.sold.list` |
| [eBay 在售商品搜索](https://dataxapi.com/zh/apis/ebay/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜 eBay 美国站在售商品，一次最多 60 个，含商品号、标题、价格、图片和链接，加 view=full 还有成色和多规格的最高价。 | $0.0003 一次 | `ebay.products.search` |
| [Etsy 商品详情](https://dataxapi.com/zh/apis/etsy/products/get/?ref=gh-ecommerce-data-api) | 用 Etsy 商品号查标题、基础标价、币种和全部图片。 | $0.0003 一次 | `etsy.products.get` |
| [Etsy 商品搜索](https://dataxapi.com/zh/apis/etsy/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜 Etsy 商品，返回标题、价格、币种、图片和店铺名、店铺编号。 | $0.002 一次 | `etsy.products.search` |
| [沃尔玛商品搜索](https://dataxapi.com/zh/apis/walmart/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜沃尔玛美国站商品，返回标题、现价和原价、评分和评价数、卖家、图片和商品号，一次约 40 个。 | $0.003 一次 | `walmart.products.search` |

### 速卖通、Temu、Shopee、Shopify 独立站

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [速卖通商品详情](https://dataxapi.com/zh/apis/aliexpress/products/get/?ref=gh-ecommerce-data-api) | 用速卖通（AliExpress）商品号查标题、描述、价格、评价数、图片和店铺。 | $0.003 一次 | `aliexpress.products.get` |
| [速卖通商品评价](https://dataxapi.com/zh/apis/aliexpress/products/reviews/list/?ref=gh-ecommerce-data-api) | 用商品号翻页取速卖通（AliExpress）买家评价：正文、星级和发表时间，一页 20 条。 | $0.003 一次 | `aliexpress.products.reviews.list` |
| [速卖通商品搜索](https://dataxapi.com/zh/apis/aliexpress/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜速卖通（AliExpress）商品，一次最多 60 个，含价格、图片、店铺名和商品号。 | $0.002 一次 | `aliexpress.products.search` |
| [Shopee 虾皮商品搜索](https://dataxapi.com/zh/apis/shopee/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜 Shopee（虾皮）新加坡站商品，返回商品号、店铺编号、价格和图片。 | $0.015 一次 | `shopee.products.search` |
| [Shopee 虾皮商品规格与库存状态](https://dataxapi.com/zh/apis/shopee/products/skus/list/?ref=gh-ecommerce-data-api) | 用商品号和店铺编号列出 Shopee（虾皮）商品的每个规格，标明现在能不能买。 | $0.0015 一次 | `shopee.products.skus.list` |
| [Shopify 店铺商品](https://dataxapi.com/zh/apis/shopify/sellers/products/list/?ref=gh-ecommerce-data-api) | 填一个 Shopify 独立站的域名，一次最多取 250 个在售商品的标题、价格和图片。 | $0.002 一次 | `shopify.sellers.products.list` |
| [Temu 商品详情](https://dataxapi.com/zh/apis/temu/products/get/?ref=gh-ecommerce-data-api) | 用 Temu 商品号查标题、价格、评价数、图片和所属店铺。 | $0.005 一次 | `temu.products.get` |
| [Temu 商品搜索](https://dataxapi.com/zh/apis/temu/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜 Temu 商品，一次最多 40 个，含价格、评价数、图片和商品号。 | $0.003 一次 | `temu.products.search` |

### TikTok Shop

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/?ref=gh-ecommerce-data-api) | 按搜索词取 TikTok Shop 美国站的商品：标题、现价和原价、评分、已售件数、店铺。 | $0.002 一次 | `tiktok.shop.products.search` |
| [TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/?ref=gh-ecommerce-data-api) | 按商品编号取 TikTok Shop 美国站的一件商品：标题、文字说明、图片、评分、评价数、已售件数，店铺和它的评分、粉丝数、在售商品数，商品页上显示的价格和运费。页面价比店铺列表和搜索里的价格高约一个运费，列表价用商品搜索取。 | $0.002 一次 | `tiktok.shop.products.get` |
| [TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list/?ref=gh-ecommerce-data-api) | 按商品编号取 TikTok Shop 美国站这件商品排在最前的 10 条买家评价：正文、评分、时间、买的规格、晒图。 | $0.002 一次 | `tiktok.shop.products.reviews.list` |
| [TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list/?ref=gh-ecommerce-data-api) | 按店铺编号取一页这家 TikTok Shop 美国站店铺在售的商品：标题、现价和原价、评分、评价数、已售件数。 | $0.002 一次 | `tiktok.shop.sellers.products.list` |
| [TikTok Shop 类目列表](https://dataxapi.com/zh/apis/tiktok/shop/categories/list/?ref=gh-ecommerce-data-api) | 一次取某个站点的整棵 TikTok Shop 类目树：类目编号、名称和上级类目。 | $0.002 一次 | `tiktok.shop.categories.list` |
| [TikTok Shop 类目商品](https://dataxapi.com/zh/apis/tiktok/shop/categories/products/list/?ref=gh-ecommerce-data-api) | 按站点和类目编号列出 TikTok Shop 商品：销量、价格、店铺和图片。 | $0.002 一次 | `tiktok.shop.categories.products.list` |
| [TikTok Shop 达人带货数据](https://dataxapi.com/zh/apis/tiktok/shop/creators/get/?ref=gh-ecommerce-data-api) | 用账号名查一个 TikTok 达人的橱窗：粉丝数、带货商品数和累计售出件数。 | $0.0015 一次 | `tiktok.shop.creators.get` |
| [TikTok Shop 达人橱窗商品](https://dataxapi.com/zh/apis/tiktok/shop/creators/products/list/?ref=gh-ecommerce-data-api) | 用账号名列出一个 TikTok 达人橱窗里的商品：标题、价格、图片和店铺编号。 | $0.0025 一次 | `tiktok.shop.creators.products.list` |
| [TikTok Shop 搜索联想词](https://dataxapi.com/zh/apis/tiktok/shop/keywords/related/?ref=gh-ecommerce-data-api) | 输入一个词，取 TikTok Shop 美国站搜索框给出的联想词和顺序。 | $0.002 一次 | `tiktok.shop.keywords.related` |
| [TikTok Shop 商品规格价格](https://dataxapi.com/zh/apis/tiktok/shop/products/skus/list/?ref=gh-ecommerce-data-api) | 用商品号列出 TikTok Shop 美国站商品的每个规格的编号、单价和币种。 | $0.002 一次 | `tiktok.shop.products.skus.list` |
| [TikTok Shop 热销榜](https://dataxapi.com/zh/apis/tiktok/shop/products/trending/?ref=gh-ecommerce-data-api) | 按站点取 TikTok Shop 热销商品：销量、价格、店铺和图片，支持马来西亚、泰国、菲律宾、新加坡、越南。 | $0.002 一次 | `tiktok.shop.products.trending` |

### 抖音商城、小红书商城、快手小店

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [小红书商品搜索](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/search/?ref=gh-ecommerce-data-api) | 按搜索词取一页小红书商城的商品：标题、现价和原价（人民币）、已售件数、图片、店铺。看到的是 App 海外地区版本的商城（地区每次可能不同），促销和能不能买可能和国内用户看到的不一样。 | $0.02 一次 | `xiaohongshu.shop.products.search` |
| [抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜抖音商城的商品，可按综合、销量、价格从低到高或从高到低排：商品编号、标题、卡片价（人民币）、主图、店铺编号，以及这张卡片是普通商品、视频带货还是直播带货（带视频或直播间编号）。 | $0.025 一次 | `douyin.shop.products.search` |
| [小红书商品详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/get/?ref=gh-ecommerce-data-api) | 按商品编号取小红书商城的一件商品：标题、现价和原价（人民币）、图片、评分、评价数、店铺。看到的是 App 海外地区版本的商品页（地区每次可能不同），促销和能不能买可能和国内用户看到的不一样。 | $0.02 一次 | `xiaohongshu.shop.products.get` |
| [小红书商品评价](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/reviews/list/?ref=gh-ecommerce-data-api) | 按商品编号取小红书商城这件商品排在最前的一页买家评价：正文、评分、买的规格、晒图、点赞数。 | $0.02 一次 | `xiaohongshu.shop.products.reviews.list` |
| [抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get/?ref=gh-ecommerce-data-api) | 按商品编号或商品链接取抖音商城的一件商品：标题、现价和原价（人民币）、已售件数、评价数、主图和详情图、店铺、规格选项、商品属性、保障服务、运费和发货地。 | $0.025 一次 | `douyin.shop.products.get` |
| [抖音商品评价](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list/?ref=gh-ecommerce-data-api) | 按商品编号或商品链接一页一页取抖音商城一件商品的买家评价，可按综合或最新排，可只看好评、中评、差评、带图视频或有追评的：正文、评价时间、买的规格、晒图、好中差评、有用数、浏览数、追评和商家回复。 | $0.025 一次 | `douyin.shop.products.reviews.list` |
| [快手小店热销榜](https://dataxapi.com/zh/apis/kuaishou/shop/products/trending/?ref=gh-ecommerce-data-api) | 取快手小店当前热销的 50 个商品：标题、价格、图片和店铺编号。 | $0.002 一次 | `kuaishou.shop.products.trending` |
| [小红书店铺详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/sellers/get/?ref=gh-ecommerce-data-api) | 用商城商品搜索或详情里的 shop.id 查店名、累计售出件数、粉丝和评分，按店计费。 | $0.045 一次 | `xiaohongshu.shop.sellers.get` |
| [小红书店铺在售商品](https://dataxapi.com/zh/apis/xiaohongshu/shop/sellers/products/list/?ref=gh-ecommerce-data-api) | 按店铺编号取一页商品，分开给商品组和规格号、原展示价、券后展示价及销量，按综合排序，续页沿用同一店号和游标。 | $0.045 一次 | `xiaohongshu.shop.sellers.products.list` |

### 其他

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [拼多多商品搜索](https://dataxapi.com/zh/apis/pinduoduo/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜一页约 20 件商品，分开返回拼单价、券后展示价、销量原文、展示销量与估算标记，可用商品号批查百亿补贴。 | $0.012 一次 | `pinduoduo.products.search` |
| [拼多多百亿补贴批量查询](https://dataxapi.com/zh/apis/pinduoduo/products/subsidy/list/?ref=gh-ecommerce-data-api) | 每批查 1 至 50 个商品号是否在当前百亿补贴池，按首次出现顺序去重，每个不同编号返回一项，整批计费，不存在的商品号也标为 false。 | $0.012 一次 | `pinduoduo.products.subsidy.list` |
| [Google 购物搜索](https://dataxapi.com/zh/apis/google_search/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜 Google 购物，返回各家店的商品标题、现价和原价、店铺、评分和评价数、图片和链接，可选 18 个国家，一次最多 10 个，适合比价。 | $0.001 一次 | `google_search.products.search` |

## 接进 AI（MCP）

一条命令接好的办法在[上面](#让-ai-直接用一条命令接好)。要自己配，先拿 Key。Claude Code：

```bash
claude mcp add --transport http --scope user dataxapi https://api.dataxapi.com/mcp --header "Authorization: Bearer $DATAXAPI_API_KEY"
```

Cursor、Cherry Studio、WorkBuddy 等支持远程 MCP 的客户端：

```json
{
  "mcpServers": {
    "dataxapi": {
      "url": "https://api.dataxapi.com/mcp",
      "headers": {
        "Authorization": "Bearer dx_..."
      }
    }
  }
}
```

接上以后直接用中文问，比如：查一下“露营椅”在京东、1688 和闲鱼的价格，按平台列最低价和中位价。AI 花钱前可以先免费查接口和价格。也可以装成技能：`npx skills add data-x-api/skills`。

## 常见问题

### 淘宝、京东、1688、闲鱼商品数据接口，不是商家能用吗？

能用。DataXAPI 注册后就能按关键词搜淘宝天猫、京东、1688 和闲鱼，不用开店，也不用申请各家开放平台的应用。同一个词四家各搜一次，合计 $0.072；京东和 1688 按商品号查一件，每次 $0.005。试用金 $0.1，按所选接口单价扣费，失败不收费。

完整说明：https://dataxapi.com/zh/answers/taobao-jd-1688-xianyu-product-data-api/?ref=gh-ecommerce-data-api

### 竞品价格监控用什么接口？按次付费，一个月多少钱

用 DataXAPI 的商品接口按编号定时查，把每次的价格存下来比较，亚马逊、京东、Temu、速卖通、1688 都能查。没有月费，查几次付几次：盯 100 个亚马逊商品、每天一次，一个月 $9.00；改盯卖家报价（每次最多 50 条），同样次数 $6.00。试用金 $0.1，按所选接口单价扣费，失败不收费。

完整说明：https://dataxapi.com/zh/answers/competitor-price-monitoring-api/?ref=gh-ecommerce-data-api

### 有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？

有。DataXAPI 用一个 Key 查亚马逊、沃尔玛、eBay、Etsy、Temu、Shopee 和速卖通，搜索都返回标题、商品链接和图片，价格的读法也基本一致。同一个词在七家各搜一次，合计 $0.03124。试用金 $0.1，按所选接口单价扣费，失败不收费。

完整说明：https://dataxapi.com/zh/answers/one-api-for-amazon-walmart-ebay-temu-shopee/?ref=gh-ecommerce-data-api

### 1688 以图搜货怎么用 API 做？一张图找到同款货源

把商品图的链接传给 DataXAPI 的 alibaba_1688.products.image.search，返回 1688 上最相近的 5 个货源，带批发价、店铺和货号，每次 $0.015。亚马逊、Temu 上看到的商品，拿主图就能反查。试用金 $0.1，按所选接口单价扣费，失败不收费。

完整说明：https://dataxapi.com/zh/answers/1688-image-search-api/?ref=gh-ecommerce-data-api

### eBay 有查已成交价格的 API 吗？2026 年还能用的办法

eBay 官方没有对外开放的，但用 DataXAPI 能按关键词查全站成交，一次最多 60 条，带成交价和成交时间，每次 $0.006。官方的 Marketplace Insights 目前不对新用户开放，老的 Finding API 已在 2025 年 2 月下线，Browse API 只查在售。试用金 $0.1，按所选接口单价扣费，失败不收费。

完整说明：https://dataxapi.com/zh/answers/ebay-sold-listings-api/?ref=gh-ecommerce-data-api

### 要不要店铺授权、开放平台应用或买家账号？

都不要。只要一把 DataXAPI Key，读的是买家打开网页就能看到的公开商品信息。

### 和淘宝、京东开放平台有什么不同？

开放平台面向商家和服务商，要资质，多数权限只给自己店铺的数据；这里查任意公开商品，适合比价、选品和看竞品。

### 怎么盯竞品价格？

京东、1688、闲鱼、亚马逊、Temu、速卖通先搜到商品、记下编号，之后只按编号查详情，每天跑一次，把 `price` 存进表里比前一天。淘宝用同一个词重新搜，或按店铺编号取整店商品来比。

### 规格不同价格不同怎么办？

京东查“京东商品规格价格与库存”，Shopee、TikTok Shop 也有规格接口；1688 商品详情加 `view=full`，带每个规格的批发价和库存。

### 价格是到手价吗？

是页面公开标的价格。领券、会员、地区不同时，你自己看到的可能更低。

### 调用出错扣钱吗？

不扣。每次返回里的 `meta.billing.amount` 写明这次扣了多少（美元）。

### 怎么翻页？

列表接口一次返回一页，把返回里的 `page.next_cursor` 作为 `cursor` 传回去取下一页，每一页单独计费。

## 相关仓库

- [social-media-export](https://github.com/data-x-api/social-media-export)：按关键词批量导出 15 个平台的帖子和评论，存成 CSV、JSON，断了接着取
- [social-media-monitor](https://github.com/data-x-api/social-media-monitor)：每天盯同行账号和关键词，日报推到飞书、企业微信、钉钉
- 其他平台的接口：[抖音](https://github.com/data-x-api/douyin-api)、[小红书](https://github.com/data-x-api/xiaohongshu-api)、[公众号和微信](https://github.com/data-x-api/wechat-api)、[视频号](https://github.com/data-x-api/wechat-channels-api)、[微博](https://github.com/data-x-api/weibo-api)、[B站](https://github.com/data-x-api/bilibili-api)、[知乎](https://github.com/data-x-api/zhihu-api)、[快手](https://github.com/data-x-api/kuaishou-api)、[AI 回答](https://github.com/data-x-api/ai-answers-api)、[TikTok](https://github.com/data-x-api/tiktok-api)、[X（推特）](https://github.com/data-x-api/x-twitter-api)、[YouTube](https://github.com/data-x-api/youtube-api)、[Reddit](https://github.com/data-x-api/reddit-api)、[Instagram](https://github.com/data-x-api/instagram-api)、[广告库](https://github.com/data-x-api/ad-library-api)
- [全部教程和问答](https://github.com/data-x-api/dataxapi/tree/main/docs/zh)

## License

MIT

<sub>接口和价格取自 DataXAPI 的目录 b69f90945cac4a0f、价格版本 202；以 [dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-ecommerce-data-api) 为准。</sub>
