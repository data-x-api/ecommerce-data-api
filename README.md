# 电商数据接口（E-commerce data API）：淘宝、京东、1688、闲鱼、亚马逊、eBay、Temu、Shopee、速卖通的商品、价格和评价

**淘宝商品搜索接口 · 京东商品价格 API · 1688 商品数据接口 · 闲鱼商品接口 · 亚马逊商品和评价 API · eBay 已成交价格 · Temu、Shopee、速卖通商品数据 · 跨平台比价 · 竞品价格监控**

这个仓库是 [DataXAPI](https://dataxapi.com/zh/?ref=gh-ecommerce-data-api) 的电商接口说明和能直接跑的脚本：54 个接口，一把 Key，按次付费，$0.0003 起，**出错不收费**。不用登录平台账号，不用 Cookie，不开浏览器。

[免费拿 Key：试用最多 333 次，不用绑卡](https://dataxapi.com/zh/signin/?button=gh-ecommerce-data-api) · [全部接口文档](https://dataxapi.com/zh/apis/?ref=gh-ecommerce-data-api) · [接进 AI（MCP）](#接进-aimcp) · [English](#english)

最低充 $10，余额不过期；支持支付宝、微信支付和银行卡。

## 全部 54 个接口

### 淘宝

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [淘宝商品搜索](https://dataxapi.com/zh/apis/taobao/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜淘宝天猫商品，返回标题、人民币价格、图片、店铺名和商品号。 | $0.03 一次 | `taobao.products.search` |
| [淘宝店铺商品](https://dataxapi.com/zh/apis/taobao/sellers/products/list/?ref=gh-ecommerce-data-api) | 用店铺编号列出一家淘宝店在卖的商品，一次最多 20 个：标题、标价、图片和商品号。 | $0.015 一次 | `taobao.sellers.products.list` |

### 京东

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [京东商品详情](https://dataxapi.com/zh/apis/jd/products/get/?ref=gh-ecommerce-data-api) | 用京东商品号查标题、现价、全部图片和店铺编号。 | $0.005 一次 | `jd.products.get` |
| [京东商品评价](https://dataxapi.com/zh/apis/jd/products/reviews/list/?ref=gh-ecommerce-data-api) | 用京东商品号翻页取买家评价：正文、星级和发表时间，一页最多 10 条。 | $0.02 一次 | `jd.products.reviews.list` |
| [京东商品搜索](https://dataxapi.com/zh/apis/jd/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜京东商品，一页 20 个，含价格、评价数、店铺和商品号，可翻页。 | $0.02 一次 | `jd.products.search` |
| [京东商品规格价格与库存](https://dataxapi.com/zh/apis/jd/products/skus/list/?ref=gh-ecommerce-data-api) | 用京东商品号列出各个规格的名称、单价和有没有货。 | $0.025 一次 | `jd.products.skus.list` |

### 1688 和阿里巴巴国际站

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [阿里巴巴国际站商品搜索](https://dataxapi.com/zh/apis/alibaba/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜阿里巴巴国际站（Alibaba.com）货源，看报价、厂家和图片，一次最多 25 个，加 view=full 带起订量。 | $0.002 一次 | `alibaba.products.search` |
| [1688 商品详情](https://dataxapi.com/zh/apis/alibaba_1688/products/get/?ref=gh-ecommerce-data-api) | 用 1688 货号或链接查价格、图片、店铺和已售件数，加 view=full 带起订量、每个规格的单价和库存、发货地和运费。 | $0.005 一次 | `alibaba_1688.products.get` |
| [1688 以图搜货](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search/?ref=gh-ecommerce-data-api) | 用一张商品图的链接在 1688 找相似货源，返回最相近的 5 个：价格、店铺和货号，有起订量时加 view=full 查看。 | $0.015 一次 | `alibaba_1688.products.image.search` |
| [1688 商品评价](https://dataxapi.com/zh/apis/alibaba_1688/products/reviews/list/?ref=gh-ecommerce-data-api) | 用 1688 货号或链接取买家评价：正文、星级、购买的规格和发表时间。 | $0.015 一次 | `alibaba_1688.products.reviews.list` |
| [1688 货源搜索](https://dataxapi.com/zh/apis/alibaba_1688/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜 1688 货源，一页最多 60 个，含人民币价格、店铺和货号，同一货号只出现一次，加 view=full 带起订量。 | $0.002 一次 | `alibaba_1688.products.search` |

### 闲鱼和得物

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [得物商品价格](https://dataxapi.com/zh/apis/dewu/products/get/?ref=gh-ecommerce-data-api) | 用得物商品号查标题、图片和人民币起价，加 view=full 带整款最高价。 | $0.015 一次 | `dewu.products.get` |
| [闲鱼商品详情](https://dataxapi.com/zh/apis/xianyu/products/get/?ref=gh-ecommerce-data-api) | 用闲鱼商品号查标价、卖家写的描述和图片，加 view=full 带是否包邮。 | $0.015 一次 | `xianyu.products.get` |
| [闲鱼热搜词](https://dataxapi.com/zh/apis/xianyu/keywords/trending/?ref=gh-ecommerce-data-api) | 取闲鱼此刻的热搜词和名次，看二手市场上大家在找什么。 | $0.002 一次 | `xianyu.keywords.trending` |
| [闲鱼商品搜索](https://dataxapi.com/zh/apis/xianyu/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜闲鱼在卖的二手商品，一次 20 个，含标价、图片、商品号和链接。 | $0.02 一次 | `xianyu.products.search` |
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
| [eBay 在售商品搜索](https://dataxapi.com/zh/apis/ebay/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜 eBay 美国站在售商品，一次最多 60 个，含商品号、标题、价格、图片和链接，加 view=full 还有成色和多规格的最高价。 | $0.0003 一次 | `ebay.products.search` |
| [eBay 已售商品记录](https://dataxapi.com/zh/apis/ebay/sold/list/?ref=gh-ecommerce-data-api) | 按关键词查 eBay 已经成交的商品，一次最多 60 条，每条有成交价、币种和商品链接，加 view=full 还有成交时间、成色和是否议价成交。 | $0.006 一次 | `ebay.sold.list` |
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
| [TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/?ref=gh-ecommerce-data-api) | 按商品编号取 TikTok Shop 美国站的一件商品：标题、文字说明、图片、评分、评价数、已售件数，店铺和它的评分、粉丝数、在售商品数，商品页上显示的价格和运费。页面价比店铺列表和搜索里的价格高约一个运费，列表价用商品搜索取。 | $0.002 一次 | `tiktok.shop.products.get` |
| [TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list/?ref=gh-ecommerce-data-api) | 按商品编号取 TikTok Shop 美国站这件商品排在最前的 10 条买家评价：正文、评分、时间、买的规格、晒图。 | $0.002 一次 | `tiktok.shop.products.reviews.list` |
| [TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/?ref=gh-ecommerce-data-api) | 按搜索词取 TikTok Shop 美国站的商品：标题、现价和原价、评分、已售件数、店铺。 | $0.002 一次 | `tiktok.shop.products.search` |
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
| [小红书商品详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/get/?ref=gh-ecommerce-data-api) | 按商品编号取小红书商城的一件商品：标题、现价和原价（人民币）、图片、评分、评价数、店铺。看到的是 App 海外地区版本的商品页（地区每次可能不同），促销和能不能买可能和国内用户看到的不一样。 | $0.02 一次 | `xiaohongshu.shop.products.get` |
| [小红书商品评价](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/reviews/list/?ref=gh-ecommerce-data-api) | 按商品编号取小红书商城这件商品排在最前的一页买家评价：正文、评分、买的规格、晒图、点赞数。 | $0.02 一次 | `xiaohongshu.shop.products.reviews.list` |
| [抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/?ref=gh-ecommerce-data-api) | 按关键词搜抖音商城的商品，可按综合、销量、价格从低到高或从高到低排：商品编号、标题、卡片价（人民币）、主图、店铺编号，以及这张卡片是普通商品、视频带货还是直播带货（带视频或直播间编号）。 | $0.025 一次 | `douyin.shop.products.search` |
| [抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get/?ref=gh-ecommerce-data-api) | 按商品编号或商品链接取抖音商城的一件商品：标题、现价和原价（人民币）、已售件数、评价数、主图和详情图、店铺、规格选项、商品属性、保障服务、运费和发货地。 | $0.025 一次 | `douyin.shop.products.get` |
| [抖音商品评价](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list/?ref=gh-ecommerce-data-api) | 按商品编号或商品链接一页一页取抖音商城一件商品的买家评价，可按综合或最新排，可只看好评、中评、差评、带图视频或有追评的：正文、评价时间、买的规格、晒图、好中差评、有用数、浏览数、追评和商家回复。 | $0.025 一次 | `douyin.shop.products.reviews.list` |
| [快手小店热销榜](https://dataxapi.com/zh/apis/kuaishou/shop/products/trending/?ref=gh-ecommerce-data-api) | 取快手小店当前热销的 50 个商品：标题、价格、图片和店铺编号。 | $0.002 一次 | `kuaishou.shop.products.trending` |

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

## 快速开始

1. [拿一把 Key](https://dataxapi.com/zh/signin/?button=gh-ecommerce-data-api)（`dx_` 开头），放进环境变量：`export DATAXAPI_API_KEY=dx_...`
2. 调一次接口：

```bash
curl -G "https://api.dataxapi.com/v1/alibaba_1688/products/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'query=数据线'
```

3. 或者跑 `examples/` 里的脚本。只用 Python 标准库（3.9 以上）；不加 `--yes` 只报价、不调用，加了才真跑，跑完告诉你实际花了多少：

| 脚本 | 做什么 | 先看要花多少 |
|---|---|---|
| [price_compare.py](examples/price_compare.py) | 同一个词查几个平台，按价格排好存成 CSV，打印每个平台的最低价和中位价 | `cd examples && python3 price_compare.py 蓝牙耳机 --site jd,alibaba_1688,xianyu` |
| [price_watch.py](examples/price_watch.py) | 按商品编号每天查京东、1688、闲鱼里固定的几件，和上一次比，写出涨跌（清单怎么写见 [教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/price-monitoring-taobao-jd-1688-xianyu.md)） | `cd examples && python3 price_watch.py watch.txt` |

## 接进 AI（MCP）

Claude Code：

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

接上以后直接用中文问，比如“查一下“露营椅”在京东、1688 和闲鱼的价格，按平台列最低价和中位价”。AI 花钱前可以先免费查接口和价格。也可以装成技能：`npx skills add data-x-api/skills`。

## 常见问题

**要不要店铺授权、开放平台应用或买家账号？**

都不要。只要一把 DataXAPI Key，读的是买家打开网页就能看到的公开商品信息。

**和淘宝、京东开放平台有什么不同？**

开放平台面向商家和服务商，要资质，多数权限只给自己店铺的数据；这里查任意公开商品，适合比价、选品和看竞品。

**怎么盯竞品价格？**

京东、1688、闲鱼、亚马逊、Temu、速卖通先搜到商品、记下编号，之后只按编号查详情，每天跑一次，把 `price` 存进表里比前一天。淘宝用同一个词重新搜，或按店铺编号取整店商品来比。

**规格不同价格不同怎么办？**

京东查“京东商品规格价格与库存”，Shopee、TikTok Shop 也有规格接口；1688 商品详情加 `view=full`，带每个规格的批发价和库存。

**价格是到手价吗？**

是页面公开标的价格。领券、会员、地区不同时，你自己看到的可能更低。

**调用出错扣钱吗？**

不扣。每次返回里的 `meta.billing.amount` 写明这次扣了多少（美元）。

**怎么翻页？**

列表接口一次返回一页，把返回里的 `page.next_cursor` 作为 `cursor` 传回去取下一页，每一页单独计费。

## English

This e-commerce product data API from DataXAPI covers Amazon, eBay, Walmart, Etsy, AliExpress, Temu, Shopee, Shopify and TikTok Shop, and the Chinese marketplaces Taobao, JD.com, 1688 and Xianyu. Search by keyword or look up a product ID to get titles, prices, images and links as JSON, with sellers, variants and reviews on many of them. There are 54 endpoints from $0.0003 a call, and you need no seller or developer account. Errors are not charged.

[Get a key](https://dataxapi.com/signin/?button=gh-ecommerce-data-api) (free trial of up to 333 calls, no card) · [All endpoints](https://dataxapi.com/apis/?ref=gh-ecommerce-data-api) · [Prices](https://dataxapi.com/prices.json?ref=gh-ecommerce-data-api)

### All 54 endpoints

#### Amazon

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Amazon product details](https://dataxapi.com/apis/amazon/products/get/?ref=gh-ecommerce-data-api) | Look up one Amazon US product by ASIN: title, description, current price, currency and every image. | $0.003 a call | `amazon.products.get` |
| [Amazon seller offers](https://dataxapi.com/apis/amazon/products/offers/list/?ref=gh-ecommerce-data-api) | List who else sells an ASIN: each seller's name, price, currency and condition, with the Buy Box offer first. | $0.002 a call | `amazon.products.offers.list` |
| [Amazon product reviews](https://dataxapi.com/apis/amazon/products/reviews/list/?ref=gh-ecommerce-data-api) | Get the customer reviews on an Amazon product page by ASIN: text, star rating and date posted. | $0.003 a call | `amazon.products.reviews.list` |
| [Amazon product search](https://dataxapi.com/apis/amazon/products/search/?ref=gh-ecommerce-data-api) | Search Amazon US by keyword: up to 60 products a page, each with its ASIN, title, image and link, and with view=full the price shown. | $0.0003 a call | `amazon.products.search` |
| [Amazon stock level](https://dataxapi.com/apis/amazon/products/stock/get/?ref=gh-ecommerce-data-api) | Check by ASIN how many units of an Amazon product can be bought now, and whether a purchase limit applies. | $0.015 a call | `amazon.products.stock.get` |
| [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending/?ref=gh-ecommerce-data-api) | Get the Amazon US Best Sellers of a category: products in rank order with price, review count and images. | $0.003 a call | `amazon.products.trending` |
| [Amazon search results with sponsored slots](https://dataxapi.com/apis/amazon/enhanced/products/search/?ref=gh-ecommerce-data-api) | See how an Amazon US search ranks: position, sponsored or organic, price, rating and review count, up to 250 products a call. | $0.00594 a call | `amazon.enhanced.products.search` |

#### eBay, Walmart and Etsy

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [eBay product search](https://dataxapi.com/apis/ebay/products/search/?ref=gh-ecommerce-data-api) | Search live eBay US listings by keyword: up to 60 a call with item ID, title, price, image and link, and with view=full the condition and the top of a price range. | $0.0003 a call | `ebay.products.search` |
| [eBay sold listings](https://dataxapi.com/apis/ebay/sold/list/?ref=gh-ecommerce-data-api) | Search eBay items that have already sold: up to 60 a call, each with its sold price, currency and link, and with view=full the time of sale, the condition and whether an offer was accepted. | $0.006 a call | `ebay.sold.list` |
| [Etsy listing details](https://dataxapi.com/apis/etsy/products/get/?ref=gh-ecommerce-data-api) | Look up one Etsy listing by its ID: title, base price, currency and every image. | $0.0003 a call | `etsy.products.get` |
| [Etsy product search](https://dataxapi.com/apis/etsy/products/search/?ref=gh-ecommerce-data-api) | Search Etsy listings by keyword: title, price, currency, images, and the shop's name and ID. | $0.002 a call | `etsy.products.search` |
| [Walmart product search](https://dataxapi.com/apis/walmart/products/search/?ref=gh-ecommerce-data-api) | Search Walmart US by keyword: title, current and original price, rating, review count, seller, image and item ID, about 40 products a call. | $0.003 a call | `walmart.products.search` |

#### AliExpress, Temu, Shopee and Shopify stores

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get/?ref=gh-ecommerce-data-api) | Look up one AliExpress product by ID: title, description, price, review count, images and shop. | $0.003 a call | `aliexpress.products.get` |
| [AliExpress product reviews](https://dataxapi.com/apis/aliexpress/products/reviews/list/?ref=gh-ecommerce-data-api) | Page through the buyer reviews of an AliExpress product: text, star rating and date, 20 a page. | $0.003 a call | `aliexpress.products.reviews.list` |
| [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search/?ref=gh-ecommerce-data-api) | Search AliExpress by keyword: up to 60 products a call with price, images, shop name and product ID. | $0.002 a call | `aliexpress.products.search` |
| [Shopee product search](https://dataxapi.com/apis/shopee/products/search/?ref=gh-ecommerce-data-api) | Search Shopee Singapore by keyword: product ID, shop ID, price and images. | $0.015 a call | `shopee.products.search` |
| [Shopee product variants](https://dataxapi.com/apis/shopee/products/skus/list/?ref=gh-ecommerce-data-api) | List every variant of a Shopee product by product and shop ID, and whether each can be bought now. | $0.0015 a call | `shopee.products.skus.list` |
| [Shopify store products](https://dataxapi.com/apis/shopify/sellers/products/list/?ref=gh-ecommerce-data-api) | Enter a Shopify store's domain and get up to 250 of its products in one call: title, price and images. | $0.002 a call | `shopify.sellers.products.list` |
| [Temu product details](https://dataxapi.com/apis/temu/products/get/?ref=gh-ecommerce-data-api) | Look up one Temu product by ID: title, price, review count, images and the shop selling it. | $0.005 a call | `temu.products.get` |
| [Temu product search](https://dataxapi.com/apis/temu/products/search/?ref=gh-ecommerce-data-api) | Search Temu by keyword: up to 40 products a call with price, review count, images and product ID. | $0.003 a call | `temu.products.search` |

#### TikTok Shop

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/?ref=gh-ecommerce-data-api) | Get a TikTok Shop product in the United States by its ID: title, description, pictures, rating, reviews, units sold, the shop with its rating, followers and products on sale, and the price and shipping fee its page shows. The page's price runs about a shipping fee above the price in the shop's list and the search, which the product search gives. | $0.002 a call | `tiktok.shop.products.get` |
| [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list/?ref=gh-ecommerce-data-api) | Get the first 10 buyers' reviews of a TikTok Shop product in the United States by the product's ID: text, rating, time, variant bought, pictures. | $0.002 a call | `tiktok.shop.products.reviews.list` |
| [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/?ref=gh-ecommerce-data-api) | Search the products of TikTok Shop in the United States by terms: title, current and original price, rating, units sold, shop. | $0.002 a call | `tiktok.shop.products.search` |
| [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/?ref=gh-ecommerce-data-api) | Get a page of the products a TikTok Shop seller in the United States has on sale by the seller's ID: title, current and original price, rating, reviews, units sold. | $0.002 a call | `tiktok.shop.sellers.products.list` |
| [TikTok Shop categories](https://dataxapi.com/apis/tiktok/shop/categories/list/?ref=gh-ecommerce-data-api) | Get a market's whole TikTok Shop category tree in one call: category ID, name and parent. | $0.002 a call | `tiktok.shop.categories.list` |
| [TikTok Shop category products](https://dataxapi.com/apis/tiktok/shop/categories/products/list/?ref=gh-ecommerce-data-api) | List TikTok Shop products by market and category ID: units sold, price, shop and images. | $0.002 a call | `tiktok.shop.categories.products.list` |
| [TikTok Shop creator sales](https://dataxapi.com/apis/tiktok/shop/creators/get/?ref=gh-ecommerce-data-api) | Look up a TikTok creator's shop by username: followers, products promoted and total units sold. | $0.0015 a call | `tiktok.shop.creators.get` |
| [TikTok Shop creator showcase](https://dataxapi.com/apis/tiktok/shop/creators/products/list/?ref=gh-ecommerce-data-api) | List the products in a TikTok creator's showcase by username: title, price, images and shop ID. | $0.0025 a call | `tiktok.shop.creators.products.list` |
| [TikTok Shop keyword suggestions](https://dataxapi.com/apis/tiktok/shop/keywords/related/?ref=gh-ecommerce-data-api) | Enter a word and get what the TikTok Shop US search box suggests, in order. | $0.002 a call | `tiktok.shop.keywords.related` |
| [TikTok Shop variant prices](https://dataxapi.com/apis/tiktok/shop/products/skus/list/?ref=gh-ecommerce-data-api) | Look up a TikTok Shop US product by ID to get each SKU’s ID, price and currency. | $0.002 a call | `tiktok.shop.products.skus.list` |
| [TikTok Shop best sellers](https://dataxapi.com/apis/tiktok/shop/products/trending/?ref=gh-ecommerce-data-api) | Get the best-selling TikTok Shop products of a market with units sold, price and shop: Malaysia, Thailand, the Philippines, Singapore and Vietnam. | $0.002 a call | `tiktok.shop.products.trending` |

#### Taobao

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Taobao product search](https://dataxapi.com/apis/taobao/products/search/?ref=gh-ecommerce-data-api) | Search Taobao and Tmall by keyword: title, price in CNY, images, shop name and product ID. | $0.03 a call | `taobao.products.search` |
| [Taobao shop products](https://dataxapi.com/apis/taobao/sellers/products/list/?ref=gh-ecommerce-data-api) | List what one Taobao shop sells by its shop ID, up to 20 a call: title, list price, images and product ID. | $0.015 a call | `taobao.sellers.products.list` |

#### JD.com

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [JD.com product details](https://dataxapi.com/apis/jd/products/get/?ref=gh-ecommerce-data-api) | Look up one JD.com product by ID: title, current price, every image and the shop's ID. | $0.005 a call | `jd.products.get` |
| [JD.com product reviews](https://dataxapi.com/apis/jd/products/reviews/list/?ref=gh-ecommerce-data-api) | Page through the buyer reviews of a JD.com product: text, rating and date, up to 10 a page. | $0.02 a call | `jd.products.reviews.list` |
| [JD.com product search](https://dataxapi.com/apis/jd/products/search/?ref=gh-ecommerce-data-api) | Search JD.com by keyword: 20 products a page with price, review count, shop and product ID. | $0.02 a call | `jd.products.search` |
| [JD.com variant prices and stock](https://dataxapi.com/apis/jd/products/skus/list/?ref=gh-ecommerce-data-api) | List the variants of a JD.com product by ID: name, price and whether each is in stock. | $0.025 a call | `jd.products.skus.list` |

#### 1688 and Alibaba.com

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/?ref=gh-ecommerce-data-api) | Search Alibaba.com by keyword: quoted price, seller and images, up to 25 a call, and with view=full the minimum order. | $0.002 a call | `alibaba.products.search` |
| [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get/?ref=gh-ecommerce-data-api) | Look up a 1688 offer by ID or link: price, images, seller and units sold, and with view=full the minimum order, each variant's price and stock, ship-from and shipping fee. | $0.005 a call | `alibaba_1688.products.get` |
| [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search/?ref=gh-ecommerce-data-api) | Find similar offers on 1688 from the link of a product photo: the 5 closest, with price, seller and offer ID, and with view=full the minimum order when available. | $0.015 a call | `alibaba_1688.products.image.search` |
| [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list/?ref=gh-ecommerce-data-api) | Get buyer reviews of a 1688 offer by ID or link: text, rating, the variant bought and date. | $0.015 a call | `alibaba_1688.products.reviews.list` |
| [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/?ref=gh-ecommerce-data-api) | Search 1688 wholesale offers by keyword: up to 60 a page with CNY price, seller and offer ID, each offer once, and with view=full the minimum order. | $0.002 a call | `alibaba_1688.products.search` |

#### Xianyu (Goofish) and Dewu (POIZON)

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Dewu (POIZON) product price](https://dataxapi.com/apis/dewu/products/get/?ref=gh-ecommerce-data-api) | Look up one Dewu (POIZON) product by ID: title, images and its lowest price in CNY, and with view=full the highest of the style. | $0.015 a call | `dewu.products.get` |
| [Xianyu listing details](https://dataxapi.com/apis/xianyu/products/get/?ref=gh-ecommerce-data-api) | Look up one Xianyu (Goofish) listing by ID: asking price, the seller's description and images, and with view=full whether shipping is free. | $0.015 a call | `xianyu.products.get` |
| [Xianyu trending searches](https://dataxapi.com/apis/xianyu/keywords/trending/?ref=gh-ecommerce-data-api) | Get the terms trending on Xianyu (Goofish) right now, in rank order: what second-hand buyers are looking for. | $0.002 a call | `xianyu.keywords.trending` |
| [Xianyu product search](https://dataxapi.com/apis/xianyu/products/search/?ref=gh-ecommerce-data-api) | Search second-hand listings on Xianyu (Goofish) by keyword: 20 a call with asking price, images, ID and link. | $0.02 a call | `xianyu.products.search` |
| [Xianyu seller listings](https://dataxapi.com/apis/xianyu/sellers/products/list/?ref=gh-ecommerce-data-api) | Page through everything one Xianyu (Goofish) seller has listed: title, asking price and images. | $0.004 a call | `xianyu.sellers.products.list` |

#### Douyin, Xiaohongshu and Kuaishou shops

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/?ref=gh-ecommerce-data-api) | Search the products of Xiaohongshu's shop by terms: title, current and original price in yuan, units sold, picture, shop. What is seen is the shop of the app's version for a region abroad (the region may differ from one call to the next): promotions and whether an item can be bought may not be what a user in China sees. | $0.02 a call | `xiaohongshu.shop.products.search` |
| [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/?ref=gh-ecommerce-data-api) | Get a product of Xiaohongshu's shop by its ID: title, current and original price in yuan, pictures, rating, reviews, shop. What is seen is the product's page in the app's version for a region abroad (the region may differ from one call to the next): promotions and whether it can be bought may not be what a user in China sees. | $0.02 a call | `xiaohongshu.shop.products.get` |
| [Xiaohongshu product reviews](https://dataxapi.com/apis/xiaohongshu/shop/products/reviews/list/?ref=gh-ecommerce-data-api) | Get the first page of buyers' reviews of a product of Xiaohongshu's shop by the product's ID: text, rating, variant bought, pictures, likes. | $0.02 a call | `xiaohongshu.shop.products.reviews.list` |
| [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/?ref=gh-ecommerce-data-api) | Search the products of Douyin's shop by keyword, in the platform's order, most sold first, or by price either way: product ID, title, the price the card shows in yuan, main picture, shop ID, and whether the card is a plain product, one sold in a video or one sold in a live stream (with the video's or the room's ID). | $0.025 a call | `douyin.shop.products.search` |
| [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/?ref=gh-ecommerce-data-api) | Get a product of Douyin's shop by its ID or link: title, current and original price in yuan, units sold, review count, main and detail pictures, shop, variant options, product properties, buyer protections, shipping and where it ships from. | $0.025 a call | `douyin.shop.products.get` |
| [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/?ref=gh-ecommerce-data-api) | Page through the buyers' reviews of a product of Douyin's shop by its ID or link, in the platform's order or newest first, all or only the good, middling, bad, with pictures or video, or followed up: text, time, variant bought, pictures, good or bad, helpful votes, views, follow-ups and the shop's reply. | $0.025 a call | `douyin.shop.products.reviews.list` |
| [Kuaishou shop best sellers](https://dataxapi.com/apis/kuaishou/shop/products/trending/?ref=gh-ecommerce-data-api) | Get the 50 products selling best in Kuaishou shops now: title, price, images and shop ID. | $0.002 a call | `kuaishou.shop.products.trending` |

### Quick start

[Create a key](https://dataxapi.com/signin/?button=gh-ecommerce-data-api), then:

```bash
export DATAXAPI_API_KEY=dx_...
curl -G "https://api.dataxapi.com/v1/amazon/enhanced/products/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'query=coffee grinder'
```

The same call in Python:

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.amazon.enhanced.products.search(query="coffee grinder")
print(result["data"])
```

Every endpoint answers in one shape: a list in `data.items` or one object in `data.item`, the next page in `page.next_cursor`, what the call cost in `meta.billing.amount`. A field the platform does not give is `null` and named in `meta.unavailable`.

Or run a script from `examples/`. They need Python 3.9 or later and nothing else, tell you the cost first, and make the calls only when you add `--yes`. `--english` sets the output and the CSV headers to English.

| Script | What it does | Command |
|---|---|---|
| [price_compare.py](examples/price_compare.py) | Search one keyword on up to 11 marketplaces, print the lowest and median price of each, save every listing as CSV | `cd examples && python3 price_compare.py "jbl go 4" --site amazon,ebay,walmart,temu --must "go 4" --english` |
| [price_watch.py](examples/price_watch.py) | Check a fixed list of products by ID once a day (Amazon, Temu, AliExpress, Etsy, JD.com, 1688, Xianyu) and print what went up or down | `cd examples && python3 price_watch.py watch.txt --english` |
| [ebay_sold.py](examples/ebay_sold.py) | Get recent eBay sales of a model, split single items from kits, faulty ones and accessories, and print the median sold price | `cd examples && python3 ebay_sold.py "canon eos m50" --must m50 --english` |

Step by step, with the output of real runs: [Track prices on Amazon, eBay, Walmart and Temu](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/track-prices-amazon-ebay-walmart-temu.md) · [Get eBay sold listings data](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/ebay-sold-listings-api.md) · [Taobao, 1688 and JD.com prices without a seller account](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/taobao-1688-jd-prices-without-a-seller-account.md).

### Use it in Claude, Cursor or ChatGPT (MCP)

Claude Code:

```bash
claude mcp add --transport http --scope user dataxapi https://api.dataxapi.com/mcp --header "Authorization: Bearer $DATAXAPI_API_KEY"
```

Cursor, in `~/.cursor/mcp.json`:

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

ChatGPT and Claude on the web or desktop: add a custom connector with the address `https://api.dataxapi.com/mcp` and sign in to DataXAPI when asked. No key to paste.

Then ask in plain words, for example: "Compare the price of a JBL Go 4 on Amazon, eBay and Walmart, leaving out cases and used ones." Your AI can look up endpoints and prices free before it spends anything.

### Questions

**Do I need a seller account, or a developer account at each marketplace?**

No. One DataXAPI key is all you need. You sign up with an email address or a Google account.

**Am I charged when a call fails?**

No, errors are not charged. `meta.billing.amount` in each answer is what that call cost, in US dollars.

**How do I get the next page?**

Where an answer has a `page.next_cursor`, send it back as `cursor` with the same parameters. Each page is a call of its own.

**How is this different from Amazon's and eBay's own APIs?**

Those serve affiliates, partners and sellers. The [Amazon Creators API](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction) needs an Associates account with 10 qualifying sales in the past 30 days, and [eBay's Buy APIs](https://developer.ebay.com/api-docs/buy/static/buy-requirements.html) are for approved partners in production. DataXAPI reads any public product with one key.

**Can I see what an item sold for on eBay?**

Yes. `ebay.sold.list` returns up to 60 sold items for a keyword, and with `view=full` the time of sale, the condition and whether an offer was accepted.

**How does it compare with other e-commerce data APIs?**

All seven of Amazon, Walmart, eBay, Etsy, AliExpress, Temu and Shopee have keyword search here, paid by the call with no monthly fee: $0.0003 on eBay, $0.003 on Walmart, $0.00594 on Amazon. [Nine services side by side](https://dataxapi.com/compare/ecommerce-product-data-apis/?ref=gh-ecommerce-data-api) shows which marketplaces each one searches and what 3,000 searches a month cost.

## License

MIT

<sub>接口和价格取自 DataXAPI 的目录 3e91a9267e4d952f、价格版本 133；以 [dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-ecommerce-data-api) 为准。</sub>
