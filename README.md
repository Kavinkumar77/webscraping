# 📚 Python Web Scraping Project

## 📌 Project Overview

This project demonstrates **web scraping using Python**. The script scrapes book information from a website and stores the extracted data into a CSV file for further analysis.

The project is suitable for **beginners** who want to learn how web scraping works using Python libraries.

---

## 🛠️ Technologies Used

* **Python 3**
* **Requests** – to send HTTP requests
* **BeautifulSoup (bs4)** – to parse HTML content
* **Pandas** – to store and export data into CSV format

---

## 📊 Data Extracted

The scraper collects the following details for each book:

* 📖 **Title**
* 💰 **Price**
* ⭐ **Rating**

The extracted data is saved in a CSV file.

---

## 📂 Project Structure

```
web-scraping-project/
│
├── scraper.py          # Main Python script
├── books_data.csv      # Output CSV file
├── requirements.txt    # Required Python libraries
└── README.md           # Project documentation
```

---

## ▶️ How to Run the Project

### 1️⃣ Install Python

Make sure **Python 3.x** is installed on your system.

### 2️⃣ Install Required Libraries

Run the following command:

```
pip install -r requirements.txt
```

### 3️⃣ Run the Script

```
python scraper.py
```

### 4️⃣ Output

After successful execution, a CSV file containing book details will be created.

---

## 📈 Sample Output

| Title                | Price  | Rating |
| -------------------- | ------ | ------ |
| A Light in the Attic | £51.77 | Three  |
| Tipping the Velvet   | £53.74 | One    |

---

## ⚠️ Disclaimer

This project is created **for educational purposes only**. Always check a website’s **robots.txt** and **terms of service** before scraping.

---

## 👨‍🎓 Author

**Kavin**
College Web Scraping Project using Python

---

## ⭐ Future Enhancements

* Scrape multiple pages automatically
* Store data in a database
* Add exception handling and logging
* Create visualizations using Matplotlib

---

✅ *This project helps beginners understand the basics of web scraping and data extraction using Python.*