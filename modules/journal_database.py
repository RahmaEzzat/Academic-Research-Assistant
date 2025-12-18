"""
قائمة بالمجلات العلمية ذات الـ Impact Factor العالي
"""

HIGH_IMPACT_JOURNALS = {
    # Top-tier multidisciplinary journals (IF > 40)
    'nature': 50.5,
    'science': 47.7,
    'cell': 45.5,
    'nature medicine': 40.8,
    'nature biotechnology': 40.1,
    
    # Computer Science & AI (IF > 10)
    'ieee transactions on pattern analysis and machine intelligence': 24.3,
    'ieee transactions on neural networks and learning systems': 14.3,
    'ieee transactions on image processing': 11.0,
    'ieee transactions on cybernetics': 11.8,
    'ieee transactions on information theory': 2.5,
    'artificial intelligence': 14.4,
    'neural networks': 7.8,
    'pattern recognition': 8.0,
    
    # Engineering (IF > 8)
    'ieee transactions on industrial electronics': 8.2,
    'ieee transactions on power electronics': 6.7,
    'ieee transactions on automatic control': 6.8,
    
    # Medicine & Biology (IF > 15)
    'lancet': 98.4,
    'new england journal of medicine': 91.2,
    'jama': 56.3,
    'nature genetics': 31.7,
    'nature immunology': 31.4,
    
    # Chemistry & Materials (IF > 10)
    'chemical reviews': 62.1,
    'nature chemistry': 24.3,
    'advanced materials': 29.4,
    'nano letters': 10.8,
    
    # Physics (IF > 8)
    'nature physics': 19.6,
    'physical review letters': 8.6,
    'reviews of modern physics': 45.9,
    
    # Mathematics & Statistics (IF > 3)
    'annals of statistics': 4.5,
    'journal of the american statistical association': 3.7,
    
    # ACM & IEEE Conferences (prestigious)
    'cvpr': 25.0,  # Estimated based on acceptance rate
    'iccv': 24.0,
    'nips': 23.0,
    'icml': 22.0,
    'aaai': 12.0,
    'ijcai': 11.0,
    'acl': 15.0,
    'emnlp': 14.0,
}

def is_high_impact_journal(publication_info: str) -> tuple[bool, float]:
    """
    تحقق إذا كانت الورقة منشورة في مجلة ذات impact factor عالي
    
    Args:
        publication_info: معلومات النشر
        
    Returns:
        (is_high_impact, estimated_if)
    """
    if not publication_info:
        return False, 0.0
    
    pub_lower = publication_info.lower()
    
    for journal, impact_factor in HIGH_IMPACT_JOURNALS.items():
        if journal in pub_lower:
            return True, impact_factor
    
    return False, 0.0

def get_journal_quality_score(publication_info: str, cited_by: int) -> float:
    """
    حساب نقاط الجودة بناءً على المجلة والاستشهادات
    
    Args:
        publication_info: معلومات النشر
        cited_by: عدد الاستشهادات
        
    Returns:
        quality_score (0-100)
    """
    is_high_impact, impact_factor = is_high_impact_journal(publication_info)
    
    # Base score from citations (0-50 points)
    citation_score = min(cited_by / 10, 50)
    
    # Bonus from journal impact factor (0-50 points)
    if is_high_impact:
        journal_score = min(impact_factor, 50)
    else:
        journal_score = 0
    
    return citation_score + journal_score
