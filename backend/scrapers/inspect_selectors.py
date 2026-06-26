import requests
from bs4 import BeautifulSoup

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

sites = {
    'barclays_laptops': 'https://www.barclays.lk/items.asp?Cc=257',
    'barclays_desktops': 'https://www.barclays.lk/items.asp?Cc=223',
    'nanotek_laptops': 'https://www.nanotek.lk/product-category/laptops/',
    'nanotek_desktops': 'https://www.nanotek.lk/product-category/desktops/',
    'techzone_laptops': 'https://techzone.lk/product-category/laptops-computers/laptops-laptops-computers/',
    'sense_laptops': 'https://www.sense.lk/product-category/laptops/',
    'sense_desktops': 'https://www.sense.lk/product-category/desktops/',
    'chama_laptops': 'https://chamacomputers.lk/product-category/laptops/',
    'chama_desktops': 'https://chamacomputers.lk/product-category/desktops/',
}

for name, url in sites.items():
    print('='*80)
    print(name, url)
    try:
        r = requests.get(url, headers=headers, timeout=20)
        print('status', r.status_code)
        if r.status_code != 200:
            print(r.text[:500])
            continue
        soup = BeautifulSoup(r.content, 'html.parser')
        print('title', soup.title.string.strip() if soup.title else 'None')
        # count some common selectors
        selectors = [
            'ul.products', 'li.product', '.woocommerce-loop-product__title', '.woocommerce-Price-amount', 'a.woocommerce-LoopProduct-link',
            '.product', '.item', '.item-box', '.product-item', '.type-product', '.product-grid', '.products', '.product-miniature', '.product-card', '.product-wrapper',
            '.product-title', '.price', '.amount', 'article', 'div.card', 'section', 'figure', '.products-list', '.product-list', '.product-thumb'
        ]
        for s in selectors:
            elems = soup.select(s)
            if elems:
                print(f'{s}: {len(elems)}')
        # print first product container if recognized
        container = None
        for s in ['ul.products', '.product-grid', '.products', '.item-box', '.product-item', '.product-miniature', '.card', '.product']:
            els = soup.select(s)
            if els:
                print('sample', s, '[0] tag', els[0].name, 'class', els[0].get('class'))
                container = els[0]
                break
        if container:
            # print sample first child with common tags
            for child in container.find_all(['article','li','div','section'], limit=20):
                print('child', child.name, child.get('class'), child.get('id'))
                if child.name in ['article','li','div']:
                    break
    except Exception as e:
        print('ERROR', e)
