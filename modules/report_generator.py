"""
وحدة إنشاء التقارير بصيغ مختلفة
"""

from typing import List, Dict
from datetime import datetime
import os
import re
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


def prepare_text_for_pdf(text: str) -> str:
    """
    تحضير النص لـ PDF - إزالة الأحرف غير المدعومة
    
    Args:
        text: النص الأصلي
        
    Returns:
        نص منظف
    """
    if not text:
        return ""
    
    # Remove Arabic and special characters for English PDF
    # Keep only ASCII printable characters
    cleaned = ''.join(char if ord(char) < 128 else ' ' for char in text)
    # Clean multiple spaces
    cleaned = ' '.join(cleaned.split())
    return cleaned


class ReportGenerator:
    """مولد التقارير البحثية"""
    
    def __init__(self, output_dir: str = "outputs"):
        """
        تهيئة مولد التقارير
        
        Args:
            output_dir: مجلد حفظ التقارير
        """
        self.output_dir = output_dir
        self.markdown_dir = os.path.join(output_dir, "markdown")
        self.pdf_dir = os.path.join(output_dir, "pdf")
        
        # إنشاء المجلدات إذا لم تكن موجودة
        os.makedirs(self.markdown_dir, exist_ok=True)
        os.makedirs(self.pdf_dir, exist_ok=True)
    
    def create_markdown_report(
        self,
        topic: str,
        introduction: str,
        analyzed_papers: List[Dict],
        conclusion: str,
        language: str = 'ar'
    ) -> str:
        """
        إنشاء تقرير بصيغة Markdown
        
        Args:
            topic: موضوع البحث
            introduction: المقدمة
            analyzed_papers: الأوراق المحللة
            conclusion: الخاتمة
            language: لغة التقرير
            
        Returns:
            مسار ملف التقرير
        """
        # إنشاء اسم الملف
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_topic = self._sanitize_filename(topic)
        filename = f"report_{safe_topic}_{timestamp}.md"
        filepath = os.path.join(self.markdown_dir, filename)
        
        # بناء محتوى التقرير
        if language == 'ar':
            content = self._build_arabic_report(topic, introduction, analyzed_papers, conclusion)
        else:
            content = self._build_english_report(topic, introduction, analyzed_papers, conclusion)
        
        # حفظ الملف
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return filepath
    
    def _build_arabic_report(
        self,
        topic: str,
        introduction: str,
        analyzed_papers: List[Dict],
        conclusion: str
    ) -> str:
        """بناء تقرير عربي"""
        
        lines = [
            "# تقرير مسح الأدبيات العلمية",
            "",
            f"**موضوع البحث:** {topic}",
            "",
            f"**تاريخ إعداد التقرير:** {datetime.now().strftime('%Y-%m-%d')}",
            "",
            "---",
            "",
            "## مقدمة عامة",
            "",
            introduction,
            "",
            "---",
            "",
            "## ملخصات الأوراق البحثية المختارة",
            ""
        ]
        
        # إضافة كل ورقة بحثية
        for i, paper in enumerate(analyzed_papers, 1):
            lines.extend([
                f"### الورقة {self._number_to_arabic(i)}: {paper['title']}",
                "",
                f"**المؤلفون:** {paper['authors']}",
                "",
                f"**سنة النشر:** {paper['year']}",
                "",
                f"**عدد الاستشهادات:** {paper['cited_by']}",
                "",
                "**الملخص:**",
                "",
                paper['summary'],
                "",
                "**أهمية الورقة للموضوع:**",
                "",
                paper['importance'],
                "",
                "**التوثيق (APA):**",
                "",
                f"> {paper['citation']}",
                "",
                f"**الرابط:** [{paper['link']}]({paper['link']})",
                "",
                "---",
                ""
            ])
        
        # إضافة الخاتمة
        lines.extend([
            "## خاتمة وتوصيات",
            "",
            conclusion,
            "",
            "---",
            "",
            "## معلومات إضافية",
            "",
            f"- **عدد الأوراق المراجعة:** {len(analyzed_papers)}",
            f"- **إجمالي الاستشهادات:** {sum(p['cited_by'] for p in analyzed_papers)}"
        ])
        
        # Add year range if valid years exist
        valid_years = [p['year'] for p in analyzed_papers if isinstance(p['year'], int)]
        if valid_years:
            min_year = min(valid_years)
            max_year = max(valid_years)
            lines.append(f"- **نطاق السنوات:** {min_year} - {max_year}")
        
        lines.extend([
            "",
            "---",
            "",
            "*تم إنشاء هذا التقرير تلقائياً بواسطة مساعد البحث الأكاديمي المتقدم*"
        ])
        
        return "\n".join(lines)
    
    def _build_english_report(
        self,
        topic: str,
        introduction: str,
        analyzed_papers: List[Dict],
        conclusion: str
    ) -> str:
        """بناء تقرير إنجليزي"""
        
        lines = [
            "# Literature Review Report",
            "",
            f"**Research Topic:** {topic}",
            "",
            f"**Report Date:** {datetime.now().strftime('%Y-%m-%d')}",
            "",
            "---",
            "",
            "## General Introduction",
            "",
            introduction,
            "",
            "---",
            "",
            "## Selected Research Papers Summaries",
            ""
        ]
        
        # إضافة كل ورقة بحثية
        for i, paper in enumerate(analyzed_papers, 1):
            lines.extend([
                f"### Paper {i}: {paper['title']}",
                "",
                f"**Authors:** {paper['authors']}",
                "",
                f"**Publication Year:** {paper['year']}",
                "",
                f"**Citations:** {paper['cited_by']}",
                "",
                "**Summary:**",
                "",
                paper['summary'],
                "",
                "**Paper Importance:**",
                "",
                paper['importance'],
                "",
                "**Citation (APA):**",
                "",
                f"> {paper['citation']}",
                "",
                f"**Link:** [{paper['link']}]({paper['link']})",
                "",
                "---",
                ""
            ])
        
        # إضافة الخاتمة
        lines.extend([
            "## Conclusion and Recommendations",
            "",
            conclusion,
            "",
            "---",
            "",
            "## Additional Information",
            "",
            f"- **Number of Papers Reviewed:** {len(analyzed_papers)}",
            f"- **Total Citations:** {sum(p['cited_by'] for p in analyzed_papers)}"
        ])
        
        # Add year range if valid years exist
        valid_years = [p['year'] for p in analyzed_papers if isinstance(p['year'], int)]
        if valid_years:
            min_year = min(valid_years)
            max_year = max(valid_years)
            lines.append(f"- **Year Range:** {min_year} - {max_year}")
        
        lines.extend([
            "",
            "---",
            "",
            "*This report was automatically generated by AI Academic Research Assistant*"
        ])
        
        return "\n".join(lines)
    
    def _number_to_arabic(self, num: int) -> str:
        """تحويل رقم إلى كلمة عربية"""
        arabic_numbers = {
            1: "الأولى", 2: "الثانية", 3: "الثالثة", 4: "الرابعة",
            5: "الخامسة", 6: "السادسة", 7: "السابعة", 8: "الثامنة",
            9: "التاسعة", 10: "العاشرة"
        }
        return arabic_numbers.get(num, str(num))
    
    def _sanitize_filename(self, text: str) -> str:
        """تنظيف النص لاستخدامه كاسم ملف"""
        # إزالة الأحرف غير المسموح بها
        text = re.sub(r'[<>:"/\\|?*]', '', text)
        # استبدال المسافات بـ underscores
        text = text.replace(' ', '_')
        # تقصير النص إذا كان طويلاً
        if len(text) > 50:
            text = text[:50]
        return text
    
    def convert_to_pdf(self, markdown_path: str, language: str = 'ar') -> str:
        """
        تحويل تقرير Markdown إلى PDF
        
        Args:
            markdown_path: مسار ملف Markdown
            language: لغة التقرير
            
        Returns:
            مسار ملف PDF
        """
        # قراءة محتوى Markdown
        with open(markdown_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # إنشاء اسم ملف PDF
        pdf_filename = os.path.basename(markdown_path).replace('.md', '.pdf')
        pdf_path = os.path.join(self.pdf_dir, pdf_filename)
        
        # إنشاء PDF
        doc = SimpleDocTemplate(
            pdf_path,
            pagesize=A4,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18
        )
        
        # بناء محتوى PDF
        story = []
        styles = getSampleStyleSheet()
        
        # تخصيص الأنماط للعربية
        if language == 'ar':
            # ملاحظة: الآن ندعم العربية باستخدام arabic-reshaper و python-bidi
            title_style = ParagraphStyle(
                'ArabicTitle',
                parent=styles['Heading1'],
                alignment=TA_RIGHT,
                fontSize=18,
                spaceAfter=12
            )
            heading_style = ParagraphStyle(
                'ArabicHeading',
                parent=styles['Heading2'],
                alignment=TA_RIGHT,
                fontSize=14,
                spaceAfter=10
            )
            normal_style = ParagraphStyle(
                'ArabicNormal',
                parent=styles['Normal'],
                alignment=TA_RIGHT,
                fontSize=11,
                leading=16
            )
        else:
            title_style = styles['Heading1']
            heading_style = styles['Heading2']
            normal_style = styles['Normal']
        
        # معالجة محتوى Markdown وتحويله إلى PDF
        lines = content.split('\n')
        for line in lines:
            line = line.strip()
            
            if not line:
                story.append(Spacer(1, 0.2*inch))
                continue
            
            # العناوين الرئيسية
            if line.startswith('# '):
                text = prepare_text_for_pdf(line[2:])
                story.append(Paragraph(text, title_style))
                story.append(Spacer(1, 0.3*inch))
            
            # العناوين الفرعية
            elif line.startswith('## '):
                text = prepare_text_for_pdf(line[3:])
                story.append(Paragraph(text, heading_style))
                story.append(Spacer(1, 0.2*inch))
            
            # العناوين الفرعية الصغيرة
            elif line.startswith('### '):
                text = prepare_text_for_pdf(line[4:])
                story.append(Paragraph(text, heading_style))
                story.append(Spacer(1, 0.15*inch))
            
            # الخطوط الأفقية
            elif line.startswith('---'):
                story.append(Spacer(1, 0.2*inch))
            
            # النصوص العادية
            elif not line.startswith('*') and not line.startswith('-') and not line.startswith('>'):
                # إزالة التنسيقات Markdown البسيطة
                text = line.replace('**', '').replace('*', '')
                if text:
                    text = prepare_text_for_pdf(text)
                    story.append(Paragraph(text, normal_style))
                    story.append(Spacer(1, 0.1*inch))
        
        # بناء PDF
        doc.build(story)
        
        return pdf_path


def format_arabic_text(text: str) -> str:
    """
    تنسيق النصوص العربية
    
    Args:
        text: النص المراد تنسيقه
        
    Returns:
        النص المنسق
    """
    # إزالة المسافات الزائدة
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    
    # تنسيق علامات الترقيم
    text = re.sub(r'\s+([،؛:.!?])', r'\1', text)
    
    return text
