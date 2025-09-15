from collections import deque
import re
import requests
from bs4 import BeautifulSoup
import urllib.parse

user_url = str(input("[+] Enter domain: "))
urls = deque([user_url])
scraped_urls = set()
emails = set()
count = 0
limit = int(input("Masukkan limit pencarian: "))

try:
    while True:
        count += 1
        if count > limit:
            break
        url = urls.popleft()
        scraped_urls.add(url)
        parts = urllib.parse.urlsplit(url)
        base_url = f'{parts.scheme}://{parts.netloc}'
        path = url[:url.find('/')+1] if '/' in parts.path else url

        print(f'{count} Memproses {url}')

        try:
            response = requests.get(url)
        except(requests.exceptions.MissingSchema, requests.exceptions.ConnectionError):
            continue

        new_emails = set(re.findall(r'[a-z0-9\.\-+_]+@\w+\.+[a-z\.]+', response.text, re.I))

        emails.update(new_emails)

        soup = BeautifulSoup(response.text, 'html.parser')
        for anchor in soup.find_all('a'):
            link = anchor.attrs['href'] if 'href' in anchor.attrs else ''
            if link.startswith('/'):
                link = base_url + url
            elif not link.startswith('http'):
                link = path + link

            if not link in urls and not link in scraped_urls:
                urls.append(link)

except KeyboardInterrupt:
    print("[- Closing!]")

print('\n Proses selesai!')
print(f'{len(emails)}  email ditemukan!\n')

for mail in emails:
    print(' ' + mail)
print("\n")