from urllib.request import urlopen
from bs4 import BeautifulSoup
import datetime
import pprint
import sys
from tqdm import tqdm
import urllib.request
pp = pprint.PrettyPrinter(indent=4)

def main():
    currentYear = int(datetime.datetime.now().year)
    inputyear = int(input("Please enter start year (> 1898): "))
    genre = input("Enter a specific movie genre: ")
    numMovies = int(input("Enter the number of movies: "))
    if inputyear > currentYear:
        print(f"No movies recorded for year {inputyear} yet!")
    else:
        for year in tqdm(range(inputyear, currentYear + 1)):
            with open(f"IMDB_Top50_{year}.txt", 'w+', encoding='utf-8') as f:
                url = f"https://www.imdb.com/search/title/?title_type=feature&release_date={year},{year}&genres={genre.lower()}"
                headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
                req = urllib.request.Request(url, headers=headers)
                html = urllib.request.urlopen(req)
                soup = BeautifulSoup(html.read(), features="html.parser")
                dataset_top50 = {}
                id = 1
                movieList = soup.find_all('li', attrs={'class': 'ipc-metadata-list-summary-item'})
                print(f"Found {len(movieList)} movies for {year}")

                num = min(len(movieList), numMovies)
                for movie in movieList[:num]:
                    h3 = movie.find('h3', attrs={'class': 'ipc-title__text'})
                    if h3 and h3.text:
                        name_value = h3.text.strip()
                        dataset_top50[id] = name_value
                        print(name_value)
                        id += 1

                for name in dataset_top50.values():
                    f.write(f"{name}\n")
            sys.stdout = sys.__stdout__

main()
