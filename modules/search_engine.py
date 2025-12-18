"""
وحدة البحث في Google Scholar باستخدام Serper API
"""

import requests
import json
from typing import List, Dict, Optional
from datetime import datetime


class ScholarSearchEngine:
    """محرك البحث في Google Scholar"""
    
    def __init__(self, api_key: str):
        """
        تهيئة محرك البحث
        
        Args:
            api_key: مفتاح Serper API
        """
        self.api_key = api_key
        self.base_url = "https://google.serper.dev/scholar"
        
    def search_google_scholar(
        self, 
        query: str, 
        num_results: int = 10,
        year_from: Optional[int] = None
    ) -> List[Dict]:
        """
        البحث في Google Scholar
        
        Args:
            query: استعلام البحث
            num_results: عدد النتائج المطلوبة
            year_from: البحث من سنة معينة فقط
            
        Returns:
            قائمة بالأوراق البحثية
        """
        headers = {
            'X-API-KEY': self.api_key,
            'Content-Type': 'application/json'
        }
        
        payload = {
            'q': query,
            'num': num_results
        }
        
        # إضافة فلتر السنة إذا كان موجوداً
        if year_from:
            payload['tbs'] = f'cdr:1,cd_min:{year_from}'
        
        try:
            response = requests.post(
                self.base_url,
                headers=headers,
                json=payload,
                timeout=30
            )
            response.raise_for_status()
            
            data = response.json()
            papers = data.get('organic', [])
            
            # تنسيق النتائج
            formatted_papers = []
            for paper in papers:
                # Handle publicationInfo - it can be a string or dict
                pub_info = paper.get('publicationInfo', '')
                if isinstance(pub_info, dict):
                    pub_info_text = pub_info.get('summary', '')
                else:
                    pub_info_text = pub_info if isinstance(pub_info, str) else ''
                
                formatted_paper = {
                    'title': paper.get('title', 'بدون عنوان'),
                    'link': paper.get('link', ''),
                    'snippet': paper.get('snippet', ''),
                    'publication_info': pub_info_text,
                    'cited_by': self._extract_citations(paper),
                    'year': self._extract_year(paper),
                    'authors': self._extract_authors(paper),
                    'pdf_link': paper.get('pdfUrl', '')  # Changed from pdfLink to pdfUrl
                }
                formatted_papers.append(formatted_paper)
            
            return formatted_papers
            
        except requests.exceptions.RequestException as e:
            print(f"خطأ في البحث: {str(e)}")
            return []
    
    def _extract_citations(self, paper: Dict) -> int:
        """استخراج عدد الاستشهادات"""
        # Try direct citedBy key first (newer API format)
        if 'citedBy' in paper:
            cited_by = paper.get('citedBy')
            if isinstance(cited_by, int):
                return cited_by
            elif isinstance(cited_by, str) and cited_by.isdigit():
                return int(cited_by)
        
        # Fallback to inlineLinks parsing (older format)
        inline_links = paper.get('inlineLinks', [])
        for link in inline_links:
            if 'Cited by' in link.get('title', ''):
                # استخراج الرقم من النص
                title = link.get('title', '')
                try:
                    return int(''.join(filter(str.isdigit, title)))
                except:
                    return 0
        return 0
    
    def _extract_year(self, paper: Dict) -> Optional[int]:
        """استخراج سنة النشر"""
        # publicationInfo is a string, not a dict
        pub_info = paper.get('publicationInfo', '')
        if isinstance(pub_info, dict):
            pub_info = pub_info.get('summary', '')
        # محاولة استخراج السنة من معلومات النشر
        import re
        # Fixed: capture full 4-digit year, not just (19|20)
        years = re.findall(r'\b(?:19|20)\d{2}\b', str(pub_info))
        if years:
            return int(years[0])
        return None
    
    def _extract_authors(self, paper: Dict) -> str:
        """استخراج أسماء المؤلفين"""
        # publicationInfo is a string, not a dict
        pub_info = paper.get('publicationInfo', '')
        if isinstance(pub_info, dict):
            pub_info = pub_info.get('summary', '')
        # المؤلفون عادة في بداية معلومات النشر
        if ' - ' in str(pub_info):
            return str(pub_info).split(' - ')[0]
        return 'غير محدد'
    
    def filter_papers(
        self, 
        papers: List[Dict], 
        min_year: int = 2018,
        sort_by_citations: bool = True
    ) -> List[Dict]:
        """
        تصفية الأوراق البحثية
        
        Args:
            papers: قائمة الأوراق
            min_year: الحد الأدنى للسنة
            sort_by_citations: ترتيب حسب الاستشهادات
            
        Returns:
            قائمة الأوراق المفلترة
        """
        # تصفية حسب السنة
        filtered = []
        for paper in papers:
            year = paper.get('year')
            if year is None or year >= min_year:
                filtered.append(paper)
        
        # ترتيب حسب الاستشهادات
        if sort_by_citations:
            filtered.sort(key=lambda x: x.get('cited_by', 0), reverse=True)
        
        return filtered
    
    def select_top_papers(self, papers: List[Dict], count: int = 7) -> List[Dict]:
        """
        اختيار أفضل الأوراق
        
        Args:
            papers: قائمة الأوراق
            count: عدد الأوراق المطلوبة
            
        Returns:
            أفضل الأوراق
        """
        return papers[:count]


def create_search_query(topic: str, language: str = 'ar') -> str:
    """
    إنشاء استعلام بحث محسّن
    
    Args:
        topic: موضوع البحث
        language: لغة البحث
        
    Returns:
        استعلام البحث المحسّن
    """
    # يمكن إضافة كلمات مفتاحية إضافية لتحسين البحث
    if language == 'ar':
        # للبحث العربي، نضيف كلمات مفتاحية بالإنجليزية أيضاً
        return topic
    else:
        return topic
