import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

def crawl_website(url, max_links=10):
    print(f"Crawling: {url}")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.exceptions.ConnectionError:
        return None, "No internet connection or invalid URL"
    except requests.exceptions.Timeout:
        return None, "Website took too long to respond"
    except requests.exceptions.HTTPError as e:
        return None, f"Website returned error: {e}"
    except Exception as e:
        return None, f"Unexpected error: {e}"

    soup = BeautifulSoup(response.text, 'html.parser')
    
    base_domain = urlparse(url).netloc
    
    links_found = {}
    
    for tag in soup.find_all('a', href=True):
        href = tag['href']
        full_url = urljoin(url, href)
        parsed = urlparse(full_url)
        
        if parsed.netloc != base_domain:
            continue
        if parsed.scheme not in ['http', 'https']:
            continue
            
        path = parsed.path.rstrip('/')
        if not path:
            path = '/'
            
        page_name = path.split('/')[-1] if path != '/' else 'home'
        if not page_name:
            page_name = path.split('/')[-2] if len(path.split('/')) > 2 else 'page'
        
        page_name = page_name[:15]
        
        if page_name not in links_found:
            links_found[page_name] = full_url
            
        if len(links_found) >= max_links:
            break
    
    if len(links_found) < 2:
        return None, "Not enough internal links found on this page. Try a larger website."
    
    pages = list(links_found.keys())
    source_name = 'home'
    
    edges = []

    for page in pages:
        if page != source_name:
            edges.append((source_name, page))

    for i, page in enumerate(pages):
        next_page = pages[(i + 1) % len(pages)]
        edges.append((page, next_page))
    
    skip_page = pages[(i + 2) % len(pages)]
    edges.append((page, skip_page))
    
    if i % 3 == 0:
        back_page = pages[(i - 1) % len(pages)]
        edges.append((page, back_page))

    edges = list(set(edges))
    edges = [(s, t) for s, t in edges if s != t]
    
    if source_name not in pages:
        pages.insert(0, source_name)
    
    return {
        'pages': pages,
        'edges': edges,
        'url_map': links_found
    }, None