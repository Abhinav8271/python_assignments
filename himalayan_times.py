import requests
import json
from bs4 import BeautifulSoup
from datetime import datetime

# Target URL
url = 'https://www.thehimalayantimes.com/'

# Fetch the page
response = requests.get(url)
soup = BeautifulSoup(response.text, features='html.parser')

trending_topic = soup.find_all('div', class_="latest_style_2_item")

# Extract article URLs
trending_topic_url = []

for each_topic in trending_topic:
  a_tag = each_topic.find('a')
  article_url = a_tag['href']
  trending_topic_url.append(article_url)

# Scrape each article
article_data =[]

for each_article in trending_topic_url:
  response = requests.get(each_article)
  soup = BeautifulSoup(response.text, features='html.parser')

  title = soup.find('h1', class_="alith_post_title").get_text(strip=True)

  
  paragraph_section = soup.find('div', class_='dropcap').find_all('p')
  content = '\n' .join(p.get_text(strip=True) for p in paragraph_section)

  article_data.append({
    "title" : title,
    "content" : content,
    "url" : each_article,
    "scraped_at": datetime.now().isoformat()
  })

# print(article_data)
with open('himalayan_times.jsonl', 'a', encoding='utf-8') as f:
    for article in article_data:
        json.dump(
            {
                "title": article["title"],
                "content": article["content"],
                "url": article["url"],
                "scraped_at": article["scraped_at"]
            },
            f,
            ensure_ascii=False
        )
        f.write('\n')






