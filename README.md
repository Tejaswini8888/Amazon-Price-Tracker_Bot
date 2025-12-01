# 📦 Amazon Price Tracker (Python)

A Python automation project that tracks the price of any Amazon product and sends an **email alert** when the price drops below your target amount.


---

## 🚀 Features

- Scrapes **live Amazon prices**
- Tracks product title + price
- Sends email alerts using Gmail App Passwords
- Uses BeautifulSoup for scraping
- Automated daily checks using `schedule`
- Environment variables for secure credentials
- Optional deployment on PythonAnywhere

---

## 🛠 Technologies Used

- Python 3
- BeautifulSoup4
- Requests
- smtplib (Gmail SMTP)
- schedule
- python-dotenv

---

## 📂 Project Structure
amazon-price-tracker-project\
├── main.py\
├── .env\
├── .gitignore\
└── README.md


---

## ⚙️ Setup Instructions

### 1️⃣ Install Requirements

### bash
pip install requests beautifulsoup4 python-dotenv schedule
### 2️⃣ Create .env File

MY_EMAIL=yourgmail@gmail.com
MY_PASSWORD=your16digitapppassword
### 3️⃣ Run Script
### bash

python main.py

You will see:

Checking price...\
Product: ...\
Price: ₹...\
🕒 Automation


The script automatically checks price every day at the set time: (optional)

schedule.every().day.at("09:00").do(check_price)


### To test instantly, you can call:


check_price()\
☁️ Deployment (Optional)\
You can deploy on PythonAnywhere to run daily even when your PC is OFF.

# 👩‍💻 Author

**Tejaswini Madarapu**  

[🔗 LinkedIn](https://www.linkedin.com/in/tejaswini-madarapu)\
[🔗GitHub Profile](https://github.com/Tejaswini8888)\
📧 tejaswinimadarapu@gmail.com