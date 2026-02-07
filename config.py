import os
from dotenv import load_dotenv

# بارگذاری متغیرها
load_dotenv()

class Config:
    # تنظیمات امنیتی
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'hex-secret-key-2026'
    
    # تنظیمات هوش مصنوعی
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    OPENAI_BASE_URL = os.environ.get('OPENAI_BASE_URL')
    AI_MODEL_NAME = os.environ.get('AI_MODEL_NAME', 'gpt-4o')
    
    # --- هایپرپارامترهای سطح بین‌المللی ---
    # Temperature: بین 0 تا 1.
    # 0.5 تا 0.7 بهترین حالت برای بات پشتیبانی است (دقیق و مودب، نه خیلی شاعرانه).
    AI_TEMPERATURE = 0.7 
    
    # Max Tokens: جلوگیری از پاسخ‌های طولانی و خسته‌کننده
    AI_MAX_TOKENS = 150

    # اطلاعات سازمانی (Knowledge Base)
    COMPANY_NAME = "Hex Softwares"
    COMPANY_INFO = """
    About Us: Hex Softwares is a leading software development company dedicated to fostering talent and innovation.
    Services: Internship programs, AI Chatbot Development, Virtual Assistants, Fraud Detection.
    Contact: +91 9695040540 | info@hexsoftwares.tech | www.hexsoftwates.tech
    Internship Projects:
    1. AI Chatbot Development (NLP, Customer Support).
    2. AI-Powered Virtual Assistant (Voice/Text, Scheduling).
    3. AI for Fraud Detection (Anomaly detection in finance).
    """