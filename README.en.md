# E-commerce product data API: prices, listings and reviews from Amazon, eBay, Walmart, Temu, Taobao, 1688 and JD.com

English | [简体中文](README.md)

This e-commerce product data API from DataXAPI covers Amazon, eBay, Walmart, Etsy, AliExpress, Temu, Shopee, Shopify and TikTok Shop, and the Chinese marketplaces Taobao, JD.com, 1688 and Xianyu. Search by keyword or look up a product ID to get titles, prices, images and links as JSON, with sellers, variants and reviews on many of them. There are 63 endpoints from $0.0003 a call, and you need no seller or developer account. Errors are not charged.

[Get a key](https://dataxapi.com/signin/?button=gh-ecommerce-data-api) ($0.10 of free trial credit, up to 333 calls here, no card) · [All endpoints](https://dataxapi.com/apis/?ref=gh-ecommerce-data-api) · [Prices](https://dataxapi.com/pricing/?ref=gh-ecommerce-data-api) · [Connect your AI in one command](#let-your-ai-use-it-one-command)

## What you can do

| Task | Endpoint | Price | Guide |
|---|---|---|---|
| Search Amazon products | [`amazon.enhanced.products.search`](https://dataxapi.com/apis/amazon/enhanced/products/search/?ref=gh-ecommerce-data-api) | $0.00594 a call | [Read](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/track-prices-amazon-ebay-walmart-temu.md) |
| Amazon product and its reviews | [`amazon.products.get`](https://dataxapi.com/apis/amazon/products/get/?ref=gh-ecommerce-data-api) | $0.003 a call | [Read](https://dataxapi.com/guides/track-amazon-competitor-prices/) |
| Sold prices on eBay | [`ebay.sold.list`](https://dataxapi.com/apis/ebay/sold/list/?ref=gh-ecommerce-data-api) | $0.006 a call | [Read](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/ebay-sold-listings-api.md) |
| Search Walmart | [`walmart.products.search`](https://dataxapi.com/apis/walmart/products/search/?ref=gh-ecommerce-data-api) | $0.003 a call | [Read](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/track-prices-amazon-ebay-walmart-temu.md) |
| Search Temu | [`temu.products.search`](https://dataxapi.com/apis/temu/products/search/?ref=gh-ecommerce-data-api) | $0.003 a call | [Read](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/track-prices-amazon-ebay-walmart-temu.md) |
| Search 1688 wholesale prices | [`alibaba_1688.products.search`](https://dataxapi.com/apis/alibaba_1688/products/search/?ref=gh-ecommerce-data-api) | $0.002 a call | [Read](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/taobao-1688-jd-prices-without-a-seller-account.md) |
| Search Taobao | [`taobao.products.search`](https://dataxapi.com/apis/taobao/products/search/?ref=gh-ecommerce-data-api) | $0.03 a call | [Read](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/taobao-1688-jd-prices-without-a-seller-account.md) |

## Let your AI use it: one command

Works for Claude Code, Codex, Cursor and WorkBuddy. [Sign up](https://dataxapi.com/signin/?button=gh-ecommerce-data-api) (free trial, no card), install Node.js 20 or later, open the client once and quit it, then run:

```bash
npx -y dataxapi@latest connect
```

Check the code in your browser and approve. There is no key to copy. It backs up your config and adds only the DataXAPI entry; add `--undo` to remove it. Open the client again and ask:

> Compare the price of a JBL Go 4 on Amazon, eBay and Walmart, leaving out cases and used ones.

Looking up endpoints and prices is free, so you can have it quote first. For other clients, see [manual setup](#use-it-in-claude-cursor-or-chatgpt-mcp).

## Quick start

[Create a key](https://dataxapi.com/signin/?button=gh-ecommerce-data-api), put it in `DATAXAPI_API_KEY`, then:

```bash
# Amazon search results with sponsored slots: $0.00594 a call
curl -G "https://api.dataxapi.com/v1/amazon/enhanced/products/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'query=coffee grinder'
```

The same call in Python:

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # DATAXAPI_API_KEY
result = dx.amazon.enhanced.products.search(query="coffee grinder")
for item in result["data"]["items"]:
    print(item)
print(result["meta"]["billing"]["amount"])
```

Or run a script from `examples/`. They need Python 3.9 or later and nothing else, tell you the cost first, and make the calls only when you add `--yes`. `--english` sets the output and the CSV headers to English.

| Script | What it does | Command |
|---|---|---|
| [price_compare.py](examples/price_compare.py) | Search one keyword on up to 11 marketplaces, print the lowest and median price of each, save every listing as CSV | `cd examples && python3 price_compare.py "jbl go 4" --site amazon,ebay,walmart,temu --must "go 4" --english` |
| [price_watch.py](examples/price_watch.py) | Check a fixed list of products by ID once a day (Amazon, Temu, AliExpress, Etsy, JD.com, 1688, Xianyu) and print what went up or down | `cd examples && python3 price_watch.py watch.txt --english` |
| [ebay_sold.py](examples/ebay_sold.py) | Get recent eBay sales of a model, split single items from kits, faulty ones and accessories, and print the median sold price | `cd examples && python3 ebay_sold.py "canon eos m50" --must m50 --english` |

Step by step, with the output of real runs: [Track prices on Amazon, eBay, Walmart and Temu](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/track-prices-amazon-ebay-walmart-temu.md) · [Get eBay sold listings data](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/ebay-sold-listings-api.md) · [Taobao, 1688 and JD.com prices without a seller account](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/taobao-1688-jd-prices-without-a-seller-account.md).

## What you get

`price_compare.py "jbl go 4"` prints the lowest and median price on each marketplace and saves every listing, with title, price, currency and link, as CSV. Real tables of six marketplaces are in [the price tracking guide](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/track-prices-amazon-ebay-walmart-temu.md).

Every endpoint answers in one shape: a list in `data.items` or one object in `data.item`, the next page in `page.next_cursor`, what the call cost in `meta.billing.amount`. A field the platform does not give is `null` and named in `meta.unavailable`.

## All 63 endpoints

### Amazon

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Amazon product details](https://dataxapi.com/apis/amazon/products/get/?ref=gh-ecommerce-data-api) | Look up one Amazon US product by ASIN: title, description, current price, currency and every image. | $0.003 a call | `amazon.products.get` |
| [Amazon seller offers](https://dataxapi.com/apis/amazon/products/offers/list/?ref=gh-ecommerce-data-api) | List who else sells an ASIN: each seller's name, price, currency and condition, with the Buy Box offer first. | $0.002 a call | `amazon.products.offers.list` |
| [Amazon product reviews](https://dataxapi.com/apis/amazon/products/reviews/list/?ref=gh-ecommerce-data-api) | Get the customer reviews on an Amazon product page by ASIN: text, star rating and date posted. | $0.003 a call | `amazon.products.reviews.list` |
| [Amazon product search](https://dataxapi.com/apis/amazon/products/search/?ref=gh-ecommerce-data-api) | Search Amazon US by keyword: up to 60 products a page, each with its ASIN, title, image and link, and with view=full the price shown. | $0.0003 a call | `amazon.products.search` |
| [Amazon stock level](https://dataxapi.com/apis/amazon/products/stock/get/?ref=gh-ecommerce-data-api) | Check by ASIN how many units of an Amazon product can be bought now, and whether a purchase limit applies. | $0.015 a call | `amazon.products.stock.get` |
| [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending/?ref=gh-ecommerce-data-api) | Get the Amazon US Best Sellers of a category: products in rank order with price, review count and images. | $0.003 a call | `amazon.products.trending` |
| [Amazon search results with sponsored slots](https://dataxapi.com/apis/amazon/enhanced/products/search/?ref=gh-ecommerce-data-api) | See how an Amazon US search ranks: position, sponsored or organic, price, rating and review count, up to 250 products a call. | $0.00594 a call | `amazon.enhanced.products.search` |

### eBay, Walmart and Etsy

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [eBay sold listings](https://dataxapi.com/apis/ebay/sold/list/?ref=gh-ecommerce-data-api) | Search eBay items that have already sold: up to 60 a call, each with its sold price, currency and link, and with view=full the time of sale, the condition and whether an offer was accepted. | $0.006 a call | `ebay.sold.list` |
| [eBay product search](https://dataxapi.com/apis/ebay/products/search/?ref=gh-ecommerce-data-api) | Search live eBay US listings by keyword: up to 60 a call with item ID, title, price, image and link, and with view=full the condition and the top of a price range. | $0.0003 a call | `ebay.products.search` |
| [Etsy listing details](https://dataxapi.com/apis/etsy/products/get/?ref=gh-ecommerce-data-api) | Look up one Etsy listing by its ID: title, base price, currency and every image. | $0.0003 a call | `etsy.products.get` |
| [Etsy product search](https://dataxapi.com/apis/etsy/products/search/?ref=gh-ecommerce-data-api) | Search Etsy listings by keyword: title, price, currency, images, and the shop's name and ID. | $0.002 a call | `etsy.products.search` |
| [Walmart product search](https://dataxapi.com/apis/walmart/products/search/?ref=gh-ecommerce-data-api) | Search Walmart US by keyword: title, current and original price, rating, review count, seller, image and item ID, about 40 products a call. | $0.003 a call | `walmart.products.search` |

### AliExpress, Temu, Shopee and Shopify stores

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

### TikTok Shop

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/?ref=gh-ecommerce-data-api) | Search the products of TikTok Shop in the United States by terms: title, current and original price, rating, units sold, shop. | $0.002 a call | `tiktok.shop.products.search` |
| [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/?ref=gh-ecommerce-data-api) | Get a TikTok Shop product in the United States by its ID: title, description, pictures, rating, reviews, units sold, the shop with its rating, followers and products on sale, and the price and shipping fee its page shows. The page's price runs about a shipping fee above the price in the shop's list and the search, which the product search gives. | $0.002 a call | `tiktok.shop.products.get` |
| [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list/?ref=gh-ecommerce-data-api) | Get the first 10 buyers' reviews of a TikTok Shop product in the United States by the product's ID: text, rating, time, variant bought, pictures. | $0.002 a call | `tiktok.shop.products.reviews.list` |
| [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/?ref=gh-ecommerce-data-api) | Get a page of the products a TikTok Shop seller in the United States has on sale by the seller's ID: title, current and original price, rating, reviews, units sold. | $0.002 a call | `tiktok.shop.sellers.products.list` |
| [TikTok Shop categories](https://dataxapi.com/apis/tiktok/shop/categories/list/?ref=gh-ecommerce-data-api) | Get a market's whole TikTok Shop category tree in one call: category ID, name and parent. | $0.002 a call | `tiktok.shop.categories.list` |
| [TikTok Shop category products](https://dataxapi.com/apis/tiktok/shop/categories/products/list/?ref=gh-ecommerce-data-api) | List TikTok Shop products by market and category ID: units sold, price, shop and images. | $0.002 a call | `tiktok.shop.categories.products.list` |
| [TikTok Shop creator sales](https://dataxapi.com/apis/tiktok/shop/creators/get/?ref=gh-ecommerce-data-api) | Look up a TikTok creator's shop by username: followers, products promoted and total units sold. | $0.0015 a call | `tiktok.shop.creators.get` |
| [TikTok Shop creator showcase](https://dataxapi.com/apis/tiktok/shop/creators/products/list/?ref=gh-ecommerce-data-api) | List the products in a TikTok creator's showcase by username: title, price, images and shop ID. | $0.0025 a call | `tiktok.shop.creators.products.list` |
| [TikTok Shop keyword suggestions](https://dataxapi.com/apis/tiktok/shop/keywords/related/?ref=gh-ecommerce-data-api) | Enter a word and get what the TikTok Shop US search box suggests, in order. | $0.002 a call | `tiktok.shop.keywords.related` |
| [TikTok Shop variant prices](https://dataxapi.com/apis/tiktok/shop/products/skus/list/?ref=gh-ecommerce-data-api) | Look up a TikTok Shop US product by ID to get each SKU’s ID, price and currency. | $0.002 a call | `tiktok.shop.products.skus.list` |
| [TikTok Shop best sellers](https://dataxapi.com/apis/tiktok/shop/products/trending/?ref=gh-ecommerce-data-api) | Get the best-selling TikTok Shop products of a market with units sold, price and shop: Malaysia, Thailand, the Philippines, Singapore and Vietnam. | $0.002 a call | `tiktok.shop.products.trending` |

### Taobao

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Taobao product search](https://dataxapi.com/apis/taobao/products/search/?ref=gh-ecommerce-data-api) | Search Taobao and Tmall by keyword: title, price in CNY, images, shop name and product ID. | $0.03 a call | `taobao.products.search` |
| [Taobao shop products](https://dataxapi.com/apis/taobao/sellers/products/list/?ref=gh-ecommerce-data-api) | List what one Taobao shop sells by its shop ID, up to 20 a call: title, list price, images and product ID. | $0.015 a call | `taobao.sellers.products.list` |

### JD.com

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [JD.com product search](https://dataxapi.com/apis/jd/products/search/?ref=gh-ecommerce-data-api) | Search JD.com by keyword: 20 products a page with price, review count, shop and product ID. | $0.02 a call | `jd.products.search` |
| [JD.com product details](https://dataxapi.com/apis/jd/products/get/?ref=gh-ecommerce-data-api) | Look up one JD.com product by ID: title, current price, every image and the shop's ID. | $0.005 a call | `jd.products.get` |
| [JD.com product reviews](https://dataxapi.com/apis/jd/products/reviews/list/?ref=gh-ecommerce-data-api) | Page through the buyer reviews of a JD.com product: text, rating and date, up to 10 a page. | $0.02 a call | `jd.products.reviews.list` |
| [JD.com variant prices and stock](https://dataxapi.com/apis/jd/products/skus/list/?ref=gh-ecommerce-data-api) | List the variants of a JD.com product by ID: name, price and whether each is in stock. | $0.025 a call | `jd.products.skus.list` |

### 1688 and Alibaba.com

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/?ref=gh-ecommerce-data-api) | Search 1688 wholesale offers by keyword: up to 60 a page with CNY price, seller and offer ID, each offer once, and with view=full the minimum order. | $0.002 a call | `alibaba_1688.products.search` |
| [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/?ref=gh-ecommerce-data-api) | Search Alibaba.com by keyword: quoted price, seller and images, up to 25 a call, and with view=full the minimum order. | $0.002 a call | `alibaba.products.search` |
| [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get/?ref=gh-ecommerce-data-api) | Look up a 1688 offer by ID or link: price, images, seller and units sold, and with view=full the minimum order, each variant's price and stock, ship-from and shipping fee. | $0.005 a call | `alibaba_1688.products.get` |
| [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search/?ref=gh-ecommerce-data-api) | Find similar offers on 1688 from the link of a product photo: the 5 closest, with price, seller and offer ID, and with view=full the minimum order when available. | $0.015 a call | `alibaba_1688.products.image.search` |
| [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list/?ref=gh-ecommerce-data-api) | Get buyer reviews of a 1688 offer by ID or link: text, rating, the variant bought and date. | $0.015 a call | `alibaba_1688.products.reviews.list` |
| [1688 source factory search](https://dataxapi.com/apis/alibaba_1688/factories/search/?ref=gh-ecommerce-data-api) | Find about 20 factories per page with member IDs, locations, main products and ad flags. | $0.02 a call | `alibaba_1688.factories.search` |
| [1688 factory profile](https://dataxapi.com/apis/alibaba_1688/factories/get/?ref=gh-ecommerce-data-api) | Check a 1688 factory’s status, staff, floor space, equipment, trade history and minimum order. | $0.003 a call | `alibaba_1688.factories.get` |
| [1688 factory product list](https://dataxapi.com/apis/alibaba_1688/factories/products/list/?ref=gh-ecommerce-data-api) | List about 20 offers per factory page with MOQ, unit, volume prices and photos. | $0.015 a call | `alibaba_1688.factories.products.list` |
| [Alibaba.com product details](https://dataxapi.com/apis/alibaba/products/get/?ref=gh-ecommerce-data-api) | Get volume pricing or SKU options, MOQ, origin, lead times and media by Alibaba.com ID or URL. | $0.002 a call | `alibaba.products.get` |

### Xianyu (Goofish) and Dewu (POIZON)

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Xianyu product search](https://dataxapi.com/apis/xianyu/products/search/?ref=gh-ecommerce-data-api) | Search second-hand listings on Xianyu (Goofish) by keyword: 20 a call with asking price, images, ID and link. | $0.02 a call | `xianyu.products.search` |
| [Dewu (POIZON) product price](https://dataxapi.com/apis/dewu/products/get/?ref=gh-ecommerce-data-api) | Look up one Dewu (POIZON) product by ID: title, images and its lowest price in CNY, and with view=full the highest of the style. | $0.015 a call | `dewu.products.get` |
| [Xianyu listing details](https://dataxapi.com/apis/xianyu/products/get/?ref=gh-ecommerce-data-api) | Look up one Xianyu (Goofish) listing by ID: asking price, the seller's description and images, and with view=full whether shipping is free. | $0.015 a call | `xianyu.products.get` |
| [Xianyu trending searches](https://dataxapi.com/apis/xianyu/keywords/trending/?ref=gh-ecommerce-data-api) | Get the terms trending on Xianyu (Goofish) right now, in rank order: what second-hand buyers are looking for. | $0.002 a call | `xianyu.keywords.trending` |
| [Xianyu seller listings](https://dataxapi.com/apis/xianyu/sellers/products/list/?ref=gh-ecommerce-data-api) | Page through everything one Xianyu (Goofish) seller has listed: title, asking price and images. | $0.004 a call | `xianyu.sellers.products.list` |

### Douyin, Xiaohongshu and Kuaishou shops

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/?ref=gh-ecommerce-data-api) | Search the products of Xiaohongshu's shop by terms: title, current and original price in yuan, units sold, picture, shop. What is seen is the shop of the app's version for a region abroad (the region may differ from one call to the next): promotions and whether an item can be bought may not be what a user in China sees. | $0.02 a call | `xiaohongshu.shop.products.search` |
| [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/?ref=gh-ecommerce-data-api) | Search the products of Douyin's shop by keyword, in the platform's order, most sold first, or by price either way: product ID, title, the price the card shows in yuan, main picture, shop ID, and whether the card is a plain product, one sold in a video or one sold in a live stream (with the video's or the room's ID). | $0.025 a call | `douyin.shop.products.search` |
| [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/?ref=gh-ecommerce-data-api) | Get a product of Xiaohongshu's shop by its ID: title, current and original price in yuan, pictures, rating, reviews, shop. What is seen is the product's page in the app's version for a region abroad (the region may differ from one call to the next): promotions and whether it can be bought may not be what a user in China sees. | $0.02 a call | `xiaohongshu.shop.products.get` |
| [Xiaohongshu product reviews](https://dataxapi.com/apis/xiaohongshu/shop/products/reviews/list/?ref=gh-ecommerce-data-api) | Get the first page of buyers' reviews of a product of Xiaohongshu's shop by the product's ID: text, rating, variant bought, pictures, likes. | $0.02 a call | `xiaohongshu.shop.products.reviews.list` |
| [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/?ref=gh-ecommerce-data-api) | Get a product of Douyin's shop by its ID or link: title, current and original price in yuan, units sold, review count, main and detail pictures, shop, variant options, product properties, buyer protections, shipping and where it ships from. | $0.025 a call | `douyin.shop.products.get` |
| [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/?ref=gh-ecommerce-data-api) | Page through the buyers' reviews of a product of Douyin's shop by its ID or link, in the platform's order or newest first, all or only the good, middling, bad, with pictures or video, or followed up: text, time, variant bought, pictures, good or bad, helpful votes, views, follow-ups and the shop's reply. | $0.025 a call | `douyin.shop.products.reviews.list` |
| [Kuaishou shop best sellers](https://dataxapi.com/apis/kuaishou/shop/products/trending/?ref=gh-ecommerce-data-api) | Get the 50 products selling best in Kuaishou shops now: title, price, images and shop ID. | $0.002 a call | `kuaishou.shop.products.trending` |
| [Xiaohongshu storefront profile](https://dataxapi.com/apis/xiaohongshu/shop/sellers/get/?ref=gh-ecommerce-data-api) | Get the shop name, lifetime units sold, followers and rating using shop.id. | $0.045 a call | `xiaohongshu.shop.sellers.get` |
| [Xiaohongshu shop inventory](https://dataxapi.com/apis/xiaohongshu/shop/sellers/products/list/?ref=gh-ecommerce-data-api) | List a shop’s SPUs, SKUs, sales and prices before and after coupons in default order. | $0.045 a call | `xiaohongshu.shop.sellers.products.list` |

### Other

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Pinduoduo product search](https://dataxapi.com/apis/pinduoduo/products/search/?ref=gh-ecommerce-data-api) | Search about 20 products per page with group and coupon prices, sales labels and an estimate flag. | $0.012 a call | `pinduoduo.products.search` |
| [Pinduoduo subsidy batch check](https://dataxapi.com/apis/pinduoduo/products/subsidy/list/?ref=gh-ecommerce-data-api) | Check subsidies for 1–50 product IDs in one batch and get one flag per distinct ID in first-seen order, with unknown IDs marked false. | $0.012 a call | `pinduoduo.products.subsidy.list` |
| [Google Shopping search](https://dataxapi.com/apis/google_search/products/search/?ref=gh-ecommerce-data-api) | Search Google Shopping by keyword: product title, current and original price, seller, rating, review count, image and link across stores, in 18 countries, up to 10 a call. Made for comparing prices. | $0.001 a call | `google_search.products.search` |

## Use it in Claude, Cursor or ChatGPT (MCP)

The one-command way is [above](#let-your-ai-use-it-one-command). To set it up by hand, get a key first. Claude Code:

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

## Questions

### Do I need a seller account, or a developer account at each marketplace?

No. One DataXAPI key is all you need. You sign up with an email address or a Google account.

### How is this different from Amazon's and eBay's own APIs?

Those serve affiliates, partners and sellers. The [Amazon Creators API](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction) needs an Associates account with 10 qualifying sales in the past 30 days, and [eBay's Buy APIs](https://developer.ebay.com/api-docs/buy/static/buy-requirements.html) are for approved partners in production. DataXAPI reads any public product with one key.

### Can I see what an item sold for on eBay?

Yes. `ebay.sold.list` returns up to 60 sold items for a keyword, and with `view=full` the time of sale, the condition and whether an offer was accepted.

### How does it compare with other e-commerce data APIs?

All seven of Amazon, Walmart, eBay, Etsy, AliExpress, Temu and Shopee have keyword search here, paid by the call with no monthly fee: $0.0003 on eBay, $0.003 on Walmart, $0.00594 on Amazon. [Nine services side by side](https://dataxapi.com/compare/ecommerce-product-data-apis/?ref=gh-ecommerce-data-api) shows which marketplaces each one searches and what 3,000 searches a month cost.

### One API for Amazon, Walmart, eBay and Etsy product data

Yes. One DataXAPI key searches Amazon, Walmart, eBay, Etsy, Temu, Shopee and AliExpress, and each search returns titles, links and images, with prices read almost the same way. The same words on all seven, once each, come to $0.03124. The $0.1 trial credit is spent at each endpoint’s price. Failed calls are free.

The whole answer: https://dataxapi.com/answers/one-api-for-amazon-walmart-ebay-temu-shopee/?ref=gh-ecommerce-data-api

### Does eBay have a sold listings API? What works in 2026

eBay has none you can sign up for, but DataXAPI searches sold listings across the site by keyword: up to 60 a call with price and sale date, for $0.006. eBay's own Marketplace Insights API is not open to new users, the Finding API was retired in February 2025, and the Browse API covers items on sale only. The $0.1 trial credit is spent at each endpoint’s price. Failed calls are free.

The whole answer: https://dataxapi.com/answers/ebay-sold-listings-api/?ref=gh-ecommerce-data-api

### Taobao, JD.com, 1688, Xianyu data API for non-sellers

Yes. Once you sign up, DataXAPI searches Taobao and Tmall, JD.com, 1688 and Xianyu by keyword, with no shop and no app on any of their open platforms. One keyword on all four comes to $0.072; one product by its ID, on JD.com or 1688, is $0.005. The $0.1 trial credit is spent at each endpoint’s price. Failed calls are free.

The whole answer: https://dataxapi.com/answers/taobao-jd-1688-xianyu-product-data-api/?ref=gh-ecommerce-data-api

### TikTok Shop product data API without seller authorization

No seller authorization needed. TikTok Shop's official API is for sellers and their partners to run their own shops, with the shop's authorization. To read any product, DataXAPI gets US-store products by search term, product ID or shop ID, with price, rating, units sold and reviews, at $0.002 a call. DataXAPI reads TikTok with 30+ endpoints, from $0.001 a call; failed calls are free. Trial credit: $0.1, charged at each endpoint’s price.

The whole answer: https://dataxapi.com/answers/tiktok-shop-product-data-api/?ref=gh-ecommerce-data-api

### Am I charged when a call fails?

No, errors are not charged. `meta.billing.amount` in each answer is what that call cost, in US dollars.

### How do I get the next page?

Where an answer has a `page.next_cursor`, send it back as `cursor` with the same parameters. Each page is a call of its own.

## Related repositories

- [social-media-export](https://github.com/data-x-api/social-media-export): export posts and comments from 15 platforms by keyword to CSV and JSON
- [social-media-monitor](https://github.com/data-x-api/social-media-monitor): watch accounts and keywords every day, reports to Slack or Discord
- Other platforms: [Douyin](https://github.com/data-x-api/douyin-api), [Xiaohongshu (RedNote)](https://github.com/data-x-api/xiaohongshu-api), [WeChat](https://github.com/data-x-api/wechat-api), [WeChat Channels](https://github.com/data-x-api/wechat-channels-api), [Weibo](https://github.com/data-x-api/weibo-api), [Bilibili](https://github.com/data-x-api/bilibili-api), [Zhihu](https://github.com/data-x-api/zhihu-api), [Kuaishou](https://github.com/data-x-api/kuaishou-api), [AI answers](https://github.com/data-x-api/ai-answers-api), [TikTok](https://github.com/data-x-api/tiktok-api), [X (Twitter)](https://github.com/data-x-api/x-twitter-api), [YouTube](https://github.com/data-x-api/youtube-api), [Reddit](https://github.com/data-x-api/reddit-api), [Instagram](https://github.com/data-x-api/instagram-api), [Ad libraries](https://github.com/data-x-api/ad-library-api)
- [Guides and every endpoint's page](https://github.com/data-x-api/dataxapi)

## License

MIT

<sub>Endpoints and prices from the DataXAPI catalog d47997e3f68b38b0, price book 197; [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-ecommerce-data-api) has the current ones.</sub>
