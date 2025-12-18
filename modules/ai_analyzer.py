"""
وحدة تحليل الأوراق البحثية باستخدام Groq AI
"""

from typing import Dict, List
from groq import Groq


class AIAnalyzer:
    """محلل الأوراق البحثية باستخدام Groq"""
    
    def __init__(self, api_key: str):
        """
        تهيئة المحلل
        
        Args:
            api_key: مفتاح Groq API
        """
        self.client = Groq(api_key=api_key)
        self.model = "llama-3.3-70b-versatile"  # Fast and high quality
        
    def analyze_paper(self, paper: Dict, language: str = 'ar') -> Dict:
        """
        تحليل ورقة بحثية واحدة
        
        Args:
            paper: بيانات الورقة البحثية
            language: لغة التلخيص
            
        Returns:
            تحليل شامل للورقة
        """
        # توليد الملخص
        summary = self.generate_summary(paper, language)
        
        # استخراج التوثيق
        citation = self.extract_apa_citation(paper)
        
        # تحديد أهمية الورقة
        importance = self.assess_importance(paper, language)
        
        return {
            'title': paper.get('title', ''),
            'summary': summary,
            'citation': citation,
            'importance': importance,
            'link': paper.get('link', ''),
            'cited_by': paper.get('cited_by', 0),
            'year': paper.get('year', 'غير محدد'),
            'authors': paper.get('authors', 'غير محدد')
        }
    
    def generate_summary(self, paper: Dict, language: str = 'ar') -> str:
        """
        توليد ملخص للورقة باستخدام Groq AI
        
        Args:
            paper: بيانات الورقة
            language: لغة الملخص
            
        Returns:
            ملخص الورقة بالعربية والإنجليزية
        """
        title = paper.get('title', '')
        snippet = paper.get('snippet', '')
        pub_info = paper.get('publication_info', '')
        
        # Bilingual prompt for Groq
        prompt = f"""Analyze this research paper and provide a BILINGUAL summary (Arabic + English).

**Paper Title:** {title}
**Available Information:** {snippet}
**Publication Info:** {pub_info}

Provide your response in this EXACT format:

**الملخص بالعربية:**
[Write 3-4 sentences in Arabic explaining: the problem, novel contribution, and importance]

**Summary in English:**
[Write 3-4 sentences in English explaining: the problem, novel contribution, and importance]

Focus on what makes this paper unique and innovative. Be specific and clear."""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=500
            )
            
            if response and response.choices:
                return response.choices[0].message.content.strip()
            else:
                # Fallback to snippet
                return f"**📝 الملخص (من Google Scholar):**\n\n{snippet}\n\n*ملاحظة: الملخص باللغة الإنجليزية كما ورد من المصدر الأصلي*"
        except Exception as e:
            print(f"Error generating summary with Groq: {str(e)}")
            # Fallback to snippet
            if snippet:
                return f"**📝 الملخص (من Google Scholar):**\n\n{snippet}\n\n*ملاحظة: الملخص باللغة الإنجليزية كما ورد من المصدر الأصلي*"
            return "**الملخص:**\n\nلم تتوفر معلومات كافية عن هذه الورقة البحثية."
    
    def extract_apa_citation(self, paper: Dict) -> str:
        """
        استخراج التوثيق بصيغة APA
        
        Args:
            paper: بيانات الورقة
            
        Returns:
            التوثيق بصيغة APA
        """
        authors = paper.get('authors', 'غير محدد')
        year = paper.get('year', 'بدون تاريخ')
        title = paper.get('title', 'بدون عنوان')
        pub_info = paper.get('publication_info', '')
        link = paper.get('link', '')
        
        # محاولة استخراج اسم المجلة أو المؤتمر
        journal = self._extract_journal_name(pub_info)
        
        # تنسيق APA أساسي
        if year != 'بدون تاريخ' and year is not None:
            citation = f"{authors} ({year}). {title}."
        else:
            citation = f"{authors} (n.d.). {title}."
        
        if journal:
            citation += f" {journal}."
        
        if link:
            citation += f" {link}"
        
        return citation
    
    def _extract_journal_name(self, pub_info: str) -> str:
        """استخراج اسم المجلة من معلومات النشر"""
        if not pub_info:
            return ""
        
        # معلومات النشر عادة تكون بصيغة: Authors - Journal, Year
        parts = pub_info.split(' - ')
        if len(parts) > 1:
            journal_part = parts[1]
            # إزالة السنة
            import re
            journal = re.sub(r',?\s*(19|20)\d{2}', '', journal_part)
            return journal.strip()
        
        return ""
    
    def assess_importance(self, paper: Dict, language: str = 'ar') -> str:
        """
        تقييم أهمية الورقة للموضوع (بدون AI)
        
        Args:
            paper: بيانات الورقة
            language: لغة التقييم
            
        Returns:
            جملة توضح أهمية الورقة
        """
        cited_by = paper.get('cited_by', 0)
        year = paper.get('year', 'غير محدد')
        
        if language == 'ar':
            if cited_by > 100:
                return f"ورقة بحثية مؤثرة جداً ({cited_by} استشهاد) وتعتبر مرجعاً أساسياً في المجال."
            elif cited_by > 20:
                return f"ورقة بحثية مهمة ({cited_by} استشهاد) تساهم في تطوير المعرفة في هذا المجال."
            else:
                return f"ورقة بحثية ذات صلة بالموضوع ({cited_by} استشهاد)."
        else:
            if cited_by > 100:
                return f"Highly influential paper ({cited_by} citations) and a key reference in the field."
            elif cited_by > 20:
                return f"Important paper ({cited_by} citations) contributing to knowledge development."
            else:
                return f"Relevant research paper ({cited_by} citations)."
    
    def identify_research_gaps(self, analyzed_papers: List[Dict], language: str = 'ar') -> str:
        """
        تحديد الفجوات البحثية من مجموعة الأوراق
        
        Args:
            analyzed_papers: قائمة الأوراق المحللة
            language: لغة التحليل
            
        Returns:
            فقرة عن الفجوات البحثية والاتجاهات المستقبلية
        """
        # تجميع ملخصات الأوراق
        summaries = "\n\n".join([
            f"**{i+1}. {paper['title']}**\n{paper['summary']}"
            for i, paper in enumerate(analyzed_papers)
        ])
        
        if language == 'ar':
            prompt = f"""
بناءً على الأوراق البحثية التالية، اكتب فقرة (150-200 كلمة) تلخص:
1. الاتجاهات البحثية الرئيسية
2. الفجوات البحثية المحتملة
3. التوصيات للأبحاث المستقبلية

الأوراق البحثية:
{summaries}

اكتب بأسلوب أكاديمي موضوعي ومباشر.
"""
        else:
            prompt = f"""
Based on the following research papers, write a paragraph (150-200 words) summarizing:
1. Main research trends
2. Potential research gaps
3. Recommendations for future research

Research Papers:
{summaries}

Write in an objective and direct academic style.
"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            if language == 'ar':
                return "تشير الأوراق المراجعة إلى عدة اتجاهات بحثية مهمة في هذا المجال. هناك حاجة لمزيد من الأبحاث لسد الفجوات المعرفية الحالية."
            else:
                return "The reviewed papers indicate several important research trends in this field. More research is needed to fill current knowledge gaps."
    
    def generate_introduction(self, topic: str, papers_count: int, language: str = 'ar') -> str:
        """
        توليد مقدمة عامة للتقرير
        
        Args:
            topic: موضوع البحث
            papers_count: عدد الأوراق
            language: لغة المقدمة
            
        Returns:
            فقرة تمهيدية
        """
        if language == 'ar':
            prompt = f"""
اكتب فقرة تمهيدية قصيرة (50-80 كلمة) لتقرير مسح أدبيات علمية حول موضوع: "{topic}"

الفقرة يجب أن:
1. تقدم الموضوع بشكل مختصر
2. تذكر أن التقرير يستعرض {papers_count} أوراق بحثية رئيسية
3. تكون بأسلوب أكاديمي رسمي

لا تذكر تفاصيل الأوراق، فقط مقدمة عامة للتقرير.
"""
        else:
            prompt = f"""
Write a short introductory paragraph (50-80 words) for a literature review report on: "{topic}"

The paragraph should:
1. Briefly introduce the topic
2. Mention that the report reviews {papers_count} key research papers
3. Use a formal academic style

Do not mention paper details, just a general introduction to the report.
"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            if language == 'ar':
                return f"يستعرض هذا التقرير {papers_count} أوراق بحثية رئيسية حول موضوع '{topic}'، بهدف توفير نظرة شاملة على الاتجاهات البحثية الحالية والمساهمات الرئيسية في هذا المجال."
            else:
                return f"This report reviews {papers_count} key research papers on '{topic}', aiming to provide a comprehensive overview of current research trends and major contributions in this field."
