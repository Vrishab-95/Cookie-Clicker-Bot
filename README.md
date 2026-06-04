# 🍪 Cookie Clicker Bot

A Python automation bot that plays Cookie Clicker automatically using Selenium WebDriver. The bot continuously clicks the main cookie, tracks available upgrades, and purchases the most expensive affordable item every 10 seconds to maximize cookie production.

## 🚀 Features

- Automatically clicks the main cookie at maximum speed.
- Monitors available upgrades and buildings.
- Purchases the most expensive affordable upgrade/building.
- Runs for a configurable duration.
- Uses Selenium WebDriver for browser automation.
- Supports the Cookie Clicker web version hosted on GitHub.

---

## 🛠 Technologies Used

- Python 3
- Selenium WebDriver
- Google Chrome
- ChromeDriver

---

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Cookie-Clicker-Bot.git
cd Cookie-Clicker-Bot
```

### 2. Create and Activate a Virtual Environment

#### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install selenium
```

### 4. Install Google Chrome

Download and install the latest version of Google Chrome:

https://www.google.com/chrome/

---

## ▶️ Usage

Run the script:

```bash
python main.py
```

The bot will:

1. Open Cookie Clicker in Chrome.
2. Select English as the language.
3. Continuously click the cookie.
4. Every 10 seconds:
   - Check available upgrades.
   - Determine the most expensive affordable item.
   - Purchase it automatically.
5. Continue running for 5 minutes (300 seconds).
6. Close the browser when finished.

---

## ⚙️ Configuration

### Change Game Duration

Modify the following line:

```python
duration_seconds = 300
```

Example for 10 minutes:

```python
duration_seconds = 600
```

### Change Purchase Interval

Modify:

```python
buy_timer = time.time() + 10
```

and

```python
buy_timer = time.time() + 10
```

to your preferred interval.

Example:

```python
buy_timer = time.time() + 5
```

for purchases every 5 seconds.

### Change Website Version

Current version:

```python
website_link = "http://ozh.github.io/cookieclicker/"
```

Official version:

```python
website_link = "https://orteil.dashnet.org/cookieclicker/"
```

---

## 📂 Project Structure

```text
Cookie-Clicker-Bot/
│
├── main.py          # Main automation script
├── README.md        # Project documentation
└── .venv/           # Virtual environment (optional)
```

---

## 🧠 How It Works

### Cookie Clicking

The bot locates the main cookie using:

```python
cookie = driver.find_element(By.ID, "bigCookie")
```

and continuously clicks it inside a loop.

### Upgrade Detection

Available upgrades are identified using:

```python
driver.find_elements(By.CSS_SELECTOR, ".unlocked.enabled")
```

Only unlocked and purchasable items are considered.

### Purchase Strategy

The bot:

1. Collects all affordable upgrades.
2. Extracts their prices.
3. Finds the most expensive affordable option.
4. Purchases it automatically.

This simple strategy generally produces better long-term cookie generation than buying the cheapest upgrade available.

---

## 📈 Future Improvements

- Upgrade prioritization based on ROI (Return on Investment).
- Automatic Golden Cookie detection and clicking.
- Statistics logging.
- Cookies-per-second tracking.
- Headless browser mode.
- Support for achievements and special upgrades.
- Smarter purchasing algorithms.

---

## ⚠️ Disclaimer

This project is intended for educational purposes and to demonstrate browser automation using Selenium. Use responsibly and comply with the terms of service of any website you automate.

---

## 👨‍💻 Author

Created by Vrishab Naik as part of learning Python automation and Selenium WebDriver.

If you found this project useful, consider giving the repository a ⭐ on GitHub.
