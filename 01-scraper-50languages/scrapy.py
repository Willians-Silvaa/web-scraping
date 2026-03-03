from urllib.request import urlopen, Request
from bs4 import BeautifulSoup
import re

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

iSpeak = input('Enter the code for your native language: ')
toLearn = input('Enter the language code you want to learn: ')

for number in range(162, 262):
    url = f'https://www.50languages.com/{iSpeak}/learn/phrasebook-lessons/{number}/{toLearn}'

    try:

        req = Request(url, headers=headers)
        html = urlopen(req)

        bs = BeautifulSoup(html.read(), 'html.parser')

        padrao_regx = re.compile(r'visible_\d+')
        ptList = bs.find_all('td', {'class': 'nativee_txtt mb-mob-0'})
        TextList = bs.find_all(id=padrao_regx)

        title = bs.find_all('h3', class_='text_lineheight')

        if len(title) >= 4:
            primary_title = title[3].text.strip()
            secondary_title = title[1].text.strip()

            print(f'{primary_title}\t{secondary_title}')
            save_name = f'{number - 161} - {secondary_title}'.replace("/", "-")

            with open(f'{save_name}.txt', 'w', encoding='utf-8') as file:
                file.write(f'{primary_title}\t{secondary_title}\n')
                for text in zip(TextList, ptList):
                    line = f'{text[0].get_text()}\t{text[1].get_text()}'
                    print(line)
                    file.write(line + '\n')
            print()

    except Exception as e:
        print(f"Error processing the lesson {number}: {e}")