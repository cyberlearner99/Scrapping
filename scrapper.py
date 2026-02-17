import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin



def news():

    BASE_URL = "https://www.bbc.com"
    url = "https://www.bbc.com/future"


    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    articles = soup.find_all("a", attrs={"data-testid": "internal-link"})
    news_data = []

    for a in articles:
        title_tag = a.find("h2")
        if title_tag:
            title = title_tag.text.strip()
        else:
            continue

    
        link = a.get("href")
        if link:
            link = urljoin(url, link)

            article_res = requests.get(link, headers=headers)
            article_soup = BeautifulSoup(article_res.text, "html.parser")
            image = get_image(article_soup)


    
       

        news_data.append({
            "title": title,
            "link": link,
            "image":image
            
        })

        # break

    return news_data
  
    # for n in news_data:
    #     print("\nTITLE:", n["title"])
    #     print("LINK:", n["link"])
    #     print("IMAGE:", n["image"])


def get_image(article_soup):
    image = None

    try:
        # Find hero image div
        hero = article_soup.find("div", {"data-testid": "hero-image"})
        
        if hero:
            imgs = hero.find_all("img")
            if len(imgs) > 1:
                img = imgs[1]
                
                # Try to get src first
                image = img.get("src")
                
                # If src is empty, try srcSet
                if not image:
                    srcset = img.get("srcSet")
                    if srcset:
                        # take last image (highest quality)
                        image = srcset.split(",")[-1].split(" ")[0]

        # remove placeholder
        if image and "grey-placeholder" in image:
            image = None
    # name = "asdasd.png"
    except Exception as e:
         print(f" Error getting image: {e}")
         image = None



    return image
