"""
دوال مساعدة للتطبيق
"""

import os
import re
from datetime import datetime
from typing import Optional


def validate_api_keys(serper_key: str, groq_key: str) -> tuple:
    """
    التحقق من صحة مفاتيح API
    
    Args:
        serper_key: مفتاح Serper API
        groq_key: مفتاح Groq API
        
    Returns:
        (is_valid, error_message)
    """
    if not serper_key or serper_key == "your_serper_api_key_here":
        return False, "مفتاح Serper API غير موجود"
    
    if not groq_key or groq_key == "your_groq_api_key_here":
        return False, "مفتاح Groq API غير موجود"
    
    # التحقق من طول المفاتيح
    if len(serper_key) < 20:
        return False, "مفتاح Serper API غير صحيح"
    
    if len(groq_key) < 20:
        return False, "مفتاح Groq API غير صحيح"
    
    return True, ""


def sanitize_filename(text: str, max_length: int = 50) -> str:
    """
    تنظيف النص لاستخدامه كاسم ملف
    
    Args:
        text: النص المراد تنظيفه
        max_length: الحد الأقصى لطول الاسم
        
    Returns:
        اسم ملف آمن
    """
    # إزالة الأحرف غير المسموح بها
    text = re.sub(r'[<>:"/\\|?*]', '', text)
    
    # استبدال المسافات بـ underscores
    text = text.replace(' ', '_')
    
    # إزالة الأحرف الخاصة الأخرى
    text = re.sub(r'[^\w\s-]', '', text)
    
    # تقصير النص إذا كان طويلاً
    if len(text) > max_length:
        text = text[:max_length]
    
    # إزالة underscores المتكررة
    text = re.sub(r'_+', '_', text)
    
    # إزالة underscores من البداية والنهاية
    text = text.strip('_')
    
    return text or "report"


def format_date(date_string: str, output_format: str = "%Y-%m-%d") -> str:
    """
    تنسيق التواريخ
    
    Args:
        date_string: النص التاريخي
        output_format: صيغة الإخراج
        
    Returns:
        التاريخ المنسق
    """
    try:
        # محاولة تحليل التاريخ
        date_obj = datetime.strptime(date_string, "%Y-%m-%d")
        return date_obj.strftime(output_format)
    except:
        return date_string


def count_words(text: str) -> int:
    """
    عد الكلمات في النص
    
    Args:
        text: النص المراد عد كلماته
        
    Returns:
        عدد الكلمات
    """
    # إزالة المسافات الزائدة
    text = re.sub(r'\s+', ' ', text.strip())
    
    if not text:
        return 0
    
    # عد الكلمات
    words = text.split()
    return len(words)


def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """
    اختصار النصوص الطويلة
    
    Args:
        text: النص المراد اختصاره
        max_length: الحد الأقصى للطول
        suffix: اللاحقة (مثل ...)
        
    Returns:
        النص المختصر
    """
    if len(text) <= max_length:
        return text
    
    # اختصار النص عند آخر مسافة قبل الحد الأقصى
    truncated = text[:max_length].rsplit(' ', 1)[0]
    return truncated + suffix


def ensure_dir_exists(directory: str) -> None:
    """
    التأكد من وجود المجلد وإنشائه إذا لم يكن موجوداً
    
    Args:
        directory: مسار المجلد
    """
    os.makedirs(directory, exist_ok=True)


def get_file_size_mb(filepath: str) -> float:
    """
    الحصول على حجم الملف بالميجابايت
    
    Args:
        filepath: مسار الملف
        
    Returns:
        حجم الملف بالميجابايت
    """
    if not os.path.exists(filepath):
        return 0.0
    
    size_bytes = os.path.getsize(filepath)
    size_mb = size_bytes / (1024 * 1024)
    return round(size_mb, 2)


def format_number(number: int) -> str:
    """
    تنسيق الأرقام بفواصل
    
    Args:
        number: الرقم المراد تنسيقه
        
    Returns:
        الرقم المنسق
    """
    return f"{number:,}"


def extract_domain(url: str) -> str:
    """
    استخراج النطاق من رابط URL
    
    Args:
        url: الرابط
        
    Returns:
        النطاق
    """
    import re
    
    # استخراج النطاق من URL
    match = re.search(r'https?://([^/]+)', url)
    if match:
        domain = match.group(1)
        # إزالة www. إذا كانت موجودة
        domain = domain.replace('www.', '')
        return domain
    
    return url


def is_valid_year(year: Optional[int], min_year: int = 1900, max_year: Optional[int] = None) -> bool:
    """
    التحقق من صحة السنة
    
    Args:
        year: السنة
        min_year: الحد الأدنى للسنة
        max_year: الحد الأقصى للسنة (افتراضياً السنة الحالية)
        
    Returns:
        صحيح إذا كانت السنة صحيحة
    """
    if year is None:
        return False
    
    if max_year is None:
        max_year = datetime.now().year
    
    return min_year <= year <= max_year


def clean_text(text: str) -> str:
    """
    تنظيف النص من الأحرف غير المرغوبة
    
    Args:
        text: النص المراد تنظيفه
        
    Returns:
        النص النظيف
    """
    # إزالة المسافات الزائدة
    text = re.sub(r'\s+', ' ', text)
    
    # إزالة الأحرف الخاصة غير المرغوبة
    text = re.sub(r'[\x00-\x08\x0b-\x0c\x0e-\x1f\x7f-\x9f]', '', text)
    
    # تنظيف المسافات من البداية والنهاية
    text = text.strip()
    
    return text
