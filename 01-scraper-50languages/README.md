# 50Languages Phrasebook Scraper

A Python-based web scraper designed to extract bilingual phrasebook lessons from the 50Languages platform. This tool automates the collection of parallel text, which is ideal for creating custom Anki decks and language studies.

## 🚀 Features

* **Bilingual Extraction:** Scrapes both the native language and the target language simultaneously.
* **Automated Lesson Range:** Iterates through specific lesson numbers (adjustable in the code).
* **Structured Output:** Saves each lesson as a `.txt` file with tab-separated values (`\t`), making it easy to import into Excel, Google Sheets, or Anki.

## 📋 Full Language Codes Reference

Use the codes below when prompted by the script:

| Language | Code | Language | Code | Language | Code |
| --- |------| --- | --- | --- | --- |
| **Adyghe** | `ad` | **Esperanto** | `eo` | **Macedonian** | `mk` |
| **Afrikaans** | `af` | **Estonian** | `et` | **Marathi** | `mr` |
| **Albanian** | `sq` | **Persian** | `fa` | **Dutch** | `nl` |
| **Amharic** | `am` | **Finnish** | `fi` | **Nynorsk** | `nn` |
| **Arabic** | `ar` | **French** | `fr` | **Norwegian** | `no` |
| **Armenian** | `hy` | **Georgian** | `ka` | **Punjabi** | `pa` |
| **Belarusian** | `be` | **German** | `de` | **Polish** | `pl` |
| **Bengali** | `bn` | **Greek** | `el` | **Portuguese (BR)** | `px` |
| **Bosnian** | `bs` | **Hebrew** | `he` | **Portuguese (PT)** | `pt` |
| **Bulgarian** | `bg` | **Hindi** | `hi` | **Romanian** | `ro` |
| **Catalan** | `ca` | **Hungarian** | `hu` | **Russian** | `ru` |
| **Chinese (Simp.)** | `zh` | **Indonesian** | `id` | **Serbian** | `sr` |
| **Croatian** | `hr` | **Italian** | `it` | **Slovak** | `sk` |
| **Czech** | `cs` | **Japanese** | `ja` | **Slovenian** | `sl` |
| **Danish** | `da` | **Kannada** | `kn` | **Spanish** | `es` |
| **Dutch** | `nl` | **Kazakh** | `kk` | **Swedish** | `sv` |
| **English (UK)** | `en` | **Korean** | `ko` | **Tagalog** | `tl` |
| **English (US)** | `em` | **Kurdish (Kur.)** | `ku` | **Tamil** | `ta` |
| **Tigrinya** | `ti` | **Kyrgyz** | `ky` | **Telugu** | `te` |
| **Turkish** | `tr` | **Latvian** | `lv` | **Thai** | `th` |
| **Ukrainian** | `uk` | **Lithuanian** | `lt` | **Urdu** | `ur` |
| **Vietnamese** | `vi` |  |  |  |  |

## ⚙️ How to Use

1. **Clone the repository:**
```bash
git clone https://github.com/Willians-Silvaa/web-scraping.git
cd web-scraping

```


2. **Install dependencies:**
```bash
pip install beautifulsoup4

```


3. **Run the script:**
```bash
python scraper.py

```