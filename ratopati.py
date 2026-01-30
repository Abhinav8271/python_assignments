import requests
from bs4 import BeautifulSoup
from datetime import datetime
import json

# Target URL
url = 'https://english.ratopati.com/'

# Fetch the page
response = requests.get(url)
soup = BeautifulSoup(response.text, features='html.parser')

trending_topic = soup.find_all('div', class_="thumb_col")

trending_article = []

for each_topic in trending_topic:
  a_tag = each_topic.find('a')
  article_url = a_tag['href']
  trending_article.append(article_url)

article_data = []

for each_article in trending_article:
  response = requests.get(each_article)
  soup = BeautifulSoup(response.text, features='html.parser')
  title = soup.find('h1').get_text(strip=True)

  paragraph_section = soup.find('div', class_="content-area").find_all('p')
  content = '\n' .join(p.get_text(strip=True) for p in paragraph_section)

  article_data.append({
    "title" : title,
    "content" : content,
    "url" : each_article,
    "scraped_at": datetime.now().isoformat()
  })

# print(article_data)

with open('ratopati.jsonl', 'a', encoding='utf-8') as f:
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

  




