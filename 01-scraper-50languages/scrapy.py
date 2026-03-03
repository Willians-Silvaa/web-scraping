from urllib.request import urlopen, Request
from bs4 import BeautifulSoup
import re

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

check = ['ad', 'am', 'ar', 'hy', 'be', 'bn', 'bg', 'zh', 'ka', 'el', 'he', 'hi', 'ja', 'kn', 'kk', 'ko', 'ku', 'ky',
         'mk', 'mr', 'fa', 'pa', 'ru', 'sr', 'ta', 'te', 'th', 'ti', 'uk', 'ur']

iSpeak = input('Native language code: ').strip().lower()
toLearn = input('Target language code: ').strip().lower()

for number in range(162, 262):
    url = f'https://www.50languages.com/{iSpeak.lower()}/learn/phrasebook-lessons/{number}/{toLearn.lower()}'

    try:
        req = Request(url, headers=headers)
        with urlopen(req) as response:
            html = response.read()

        bs = BeautifulSoup(html, 'html.parser')
        ptList = bs.find_all('td', {'class': 'nativee_txtt mb-mob-0'})

        if toLearn not in check:
            pattern_regx = re.compile(r'visible_\d+')
            TextList = bs.find_all(id=pattern_regx)
        else:
            TextList = bs.find_all('span', {'class': 'hide-item phrase-display hide-text-btn text-blue default_phrase'})

        title = bs.find_all('h3', class_='text_lineheight')

        if len(title) >= 4 and len(TextList) > 0:
            primary_title = title[3].text.strip()
            secondary_title = title[1].text.strip()

            save_name = f'{number - 161:02d} - {secondary_title}'.replace("/", "-")

            with open(f'{save_name}.txt', 'w', encoding='utf-8') as file:
                file.write(f'{primary_title}\t{secondary_title}\n')
                for target, native in zip(TextList, ptList):
                    line = f'{target.get_text(strip=True)}\t{native.get_text(strip=True)}'
                    file.write(line + '\n')

            print(f'Saved: {save_name}.txt')

    except Exception as e:
        print(f"Error in lesson {number}: {e}")