import requests
from bs4 import BeautifulSoup
import sys
from urllib.parse import urljoin, urlparse
import termcolor


target_url = "http://testphp.vulnweb.com"

def crawl_links(target_url):
    headers = {
        'User-Agent' : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    try:
        res = requests.get(target_url,headers=headers,timeout=3)
        res.raise_for_status()
        
        soup = BeautifulSoup(res.content, 'lxml')
        all_links = soup.find_all('a')
        
        print(termcolor.colored(f"[+] Found {len(all_links)} total links on {target_url}", 'yellow'))

        internal_links = set() 
        external_links = set()

        ana_domain = urlparse(target_url).netloc

        for link in all_links:
            href = link.get('href')

            if not href:
                continue
            if href.startswith('#') or href.startswith('javascript:'):
                continue
            tam_link = urljoin(target_url, href)
            
            link_domaini = urlparse(tam_link).netloc

            if ana_domain == link_domaini:
                internal_links.add(tam_link)
            else:
                external_links.add(tam_link)


        print(termcolor.colored(f"\n--- Found {len(internal_links)} INTERNAL Links (Targets) ---", 'green'))
        for internal_link in internal_links:
            print(f"  [TARGET] {internal_link}")
            
        print(termcolor.colored(f"\n--- Found {len(external_links)} EXTERNAL Links (Noise) ---", 'red'))
        for external_link in external_links:
            print(f"  [NOISE] {external_link}")


    except requests.exceptions.HTTPError as e:
        print(f"[ERROR] HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print(f"[ERROR] Connection Error: Could not connect to {target_url}")
    except requests.exceptions.Timeout:
        print(f"[ERROR] Request timed out.")
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] An unexpected error occurred: {e}")
    except ImportError:
        print("[ERROR] 'bs4', 'lxml', or 'termcolor' not installed. Please run: pip install beautifulsoup4 lxml termcolor")
    
if __name__ == "__main__":
    print("---Simple Web Crawler (v1.0) started---")
    crawl_links(target_url)
    print("\n---Crawling finished---")