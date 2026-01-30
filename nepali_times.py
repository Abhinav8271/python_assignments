import requests
from bs4 import BeautifulSoup
from datetime import datetime
import json

# Target URL
url = 'https://nepalitimes.com/'

# Fetch the page
response = requests.get(url)
soup = BeautifulSoup(response.text, features='html.parser')

# Extract the url
trending_topics_section = soup.find('article', class_='list')

trending_paths = []
for each_topic in trending_topics_section:
    a_tag = each_topic.find_parent('a')
    if a_tag:
        trending_paths.append(a_tag['href'])

trending_articles_urls = []
for each_path in trending_paths:
    full_url = 'https://nepalitimes.com/' + each_path
    trending_articles_urls.append(full_url)


# print("Trending Articles URLs:", trending_articles_urls)
# Visit trending articles and extract title, author, date and content
articles_data = []
for article_url in trending_articles_urls:
    article_response = requests.get(article_url)
    article_soup = BeautifulSoup(article_response.text, features='html.parser')

    
    title = article_soup.find('h1').get_text(strip=True)
    content_paragraphs = article_soup.find('div', class_='article__text').find_all('p')
    content = '\n'.join(p.get_text(strip=True) for p in content_paragraphs)
    
    articles_data.append({
        'title': title,
        'content': content,
        'url': article_url,
        'scraped_at': datetime.now().isoformat()
    })

# print(articles_data)



with open('nepali_times.jsonl', 'a', encoding='utf-8') as f:
    for article in articles_data:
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


