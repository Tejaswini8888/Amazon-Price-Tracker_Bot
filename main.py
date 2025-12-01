import requests
from bs4 import BeautifulSoup
import smtplib
import ssl
from email.message import EmailMessage
import schedule
import time
import os
from dotenv import load_dotenv

# Load email + password safely from .env file
load_dotenv()

def check_price():
    print("Checking price...")

    # Amazon product URL
    AMAZON_URL = "https://www.amazon.in/dp/B09LR5Q1LX"

    # Fake browser headers (so Amazon doesn't block us)
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Referer": "https://www.google.com/"
    }

    # Send request to Amazon
    response = requests.get(AMAZON_URL, headers=headers)

    # Parse the HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # ----- Extract Product Title -----
    title_tag = soup.find(id="productTitle")
    title = title_tag.get_text().strip() if title_tag else "Title not found"

    # ----- Extract Product Price -----
    price = None
    selectors = [
        ("span", "a-offscreen"),     # Most common price tag
        ("span", "a-price-whole"),
        ("span", "a-price"),
        ("span", "a-size-medium a-color-price priceBlockBuyingPriceString"),
    ]

    # Try each selector until we find a valid price
    for tag, cls in selectors:
        price_tag = soup.find(tag, class_=cls)
        if price_tag:
            # Clean the price (remove ₹ symbol + commas)
            price_text = price_tag.get_text().replace("₹", "").replace(",", "").strip()
            if price_text and price_text.replace(".", "", 1).isdigit():
                price = float(price_text)
                break

    # Show product name and price
    print("Product:", title)
    if price:
        print("Price: ₹", price)
    else:
        print("Price not found")

    # ----- Email credentials from .env -----
    MY_EMAIL = os.getenv("MY_EMAIL")
    MY_PASSWORD = os.getenv("MY_PASSWORD")

    # Set your alert price
    TARGET_PRICE = 1000

    # ----- If price is lower than target, send email -----
    if price is not None:
        if price < TARGET_PRICE:
            subject = "Amazon Price Drop Alert!"
            body = f"The price dropped!\n\nProduct: {title}\nCurrent Price: ₹{price}\nLink: {AMAZON_URL}"

            # Create email message object
            msg = EmailMessage()
            msg["Subject"] = subject
            msg["From"] = MY_EMAIL
            msg["To"] = MY_EMAIL
            msg.set_content(body)  # Supports ₹ symbol

            context = ssl.create_default_context()

            # Send email using Gmail SMTP
            with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
                server.login(MY_EMAIL, MY_PASSWORD)
                server.send_message(msg)

            print("📧 Email sent successfully!")
        else:
            print(f"😐 No price drop yet — Current price: ₹{price}")

# Run the function once immediately
check_price()

# Schedule the script to run every day at 9 AM
schedule.every().day.at("09:00").do(check_price)

print("Automation started... Waiting for next run.")

# Keep the program running forever
while True:
    schedule.run_pending()
    time.sleep(1)
