"""
مساعد البحث الأكاديمي المتقدم
AI Academic Research Assistant

تطبيق Streamlit لمساعدة الباحثين في إجراء مسح سريع للأدبيات العلمية
"""

import streamlit as st
import os
from dotenv import load_dotenv
from datetime import datetime
import time

# استيراد الوحدات المخصصة
from modules.search_engine import ScholarSearchEngine, create_search_query
from modules.ai_analyzer import AIAnalyzer
from modules.report_generator import ReportGenerator
from modules.utils import validate_api_keys, sanitize_filename, format_number

# تحميل المتغيرات البيئية
load_dotenv()

# إعدادات الصفحة
st.set_page_config(
    page_title="مساعد البحث الأكاديمي المتقدم",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# تنسيقات CSS مخصصة
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&display=swap');
    
    * {
        font-family: 'Cairo', sans-serif;
    }
    
    .main {
        direction: rtl;
        text-align: right;
    }
    
    h1, h2, h3 {
        color: #1e3a8a;
        font-weight: 700;
    }
    
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        border: none;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(102, 126, 234, 0.6);
    }
    
    .paper-card {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        box_shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        border-right: 4px solid #10b981;
        transition: all 0.3s ease;
    }
    
    .paper-card:hover {
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.12);
        transform: translateX(-5px);
    }
    
    .metric-card {
        background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
    }
    
    .success-message {
        background: #d1fae5;
        color: #065f46;
        transition: transform 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 24px rgba(0,0,0,0.3);
    }
    
    /* Citation box */
    .citation-box {
        background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #60a5fa;
        margin: 1rem 0;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    .citation-box a {
        color: #60a5fa;
        text-decoration: none;
        font-weight: 500;
    }
    
    .citation-box a:hover {
        color: #93c5fd;
        text-decoration: underline;
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(102, 126, 234, 0.6);
    }
    
    /* Sidebar */
    .css-1d391kg {
        background: linear-gradient(to bottom, #1e293b, #334155);
    }
    
    /* Success/Error messages */
    .success-message {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
    }
    
    .error-message {
        background: linear_gradient(135deg, #ef4444 0%, #dc2626 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        box-shadow: 0 4px 12px rgba(239, 68, 68, 0.3);
    }
    
    /* Progress bar */
    .stProgress > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #334155 0%, #475569 100%);
        border-radius: 10px;
        font-weight: 600;
    }
    
    /* Text styling */
    h1, h2, h3 {
        color: #f8fafc;
        font-weight: 700;
    }
    
    /* Info boxes */
    .stInfo {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# العنوان الرئيسي
st.markdown("""
<div style='text-align: center; padding: 2rem 0; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 15px; margin-bottom: 2rem; box-shadow: 0 8px 16px rgba(0,0,0,0.2);'>
    <h1 style='color: white; margin: 0; font-size: 3rem; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);'>🎓 مساعد البحث الأكاديمي</h1>
    <p style='font-size: 1.3rem; color: #e0e7ff; margin-top: 0.5rem;'>AI Academic Research Assistant</p>
    <p style='color: #c7d2fe; font-size: 1.1rem;'>مسح سريع وشامل للأدبيات العلمية بقوة الذكاء الاصطناعي</p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# الشريط الجانبي
with st.sidebar:
    # التحقق من مفاتيح API (مخفي)
    serper_key = os.getenv("SERPER_API_KEY", "")
    groq_key = os.getenv("GROQ_API_KEY", "")
    
    # التحقق من صحة المفاتيح (بدون عرض)
    keys_valid, error_msg = validate_api_keys(serper_key, groq_key)
    
    # إعدادات البحث في expander
    with st.expander("⚙️ إعدادات البحث", expanded=True):
        min_year = st.slider(
            "📅 البحث من سنة",
            min_value=2000,
            max_value=datetime.now().year,
            value=2018,
            help="البحث عن أوراق منشورة من هذه السنة فصاعداً"
        )
        
        num_papers = st.slider(
            "📚 عدد الأوراق المطلوبة",
            min_value=3,
            max_value=15,
            value=7,
            help="عدد الأوراق البحثية التي سيتم تحليلها"
        )
        
        min_citations = st.slider(
            "📊 الحد الأدنى للاستشهادات",
            min_value=0,
            max_value=500,
            value=0,
            step=10,
            help="تصفية الأوراق حسب عدد الاستشهادات (0 = بدون تصفية)"
        )
        
        language = st.selectbox(
            "🌐 لغة التقرير",
            options=["ar", "en"],
            format_func=lambda x: "العربية 🇸🇦" if x == "ar" else "English 🇬🇧",
            help="اللغة المفضلة لكتابة التقرير"
        )

# القسم الرئيسي
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 🔍 ابدأ البحث")
    
    # حقل إدخال موضوع البحث
    research_topic = st.text_area(
        "أدخل عنوان البحث أو الموضوع البحثي",
        height=100,
        placeholder="مثال: الذكاء الاصطناعي في التعليم\nأو: Machine Learning in Healthcare",
        help="يمكنك الكتابة بالعربية أو الإنجليزية"
    )
    
    # زر البحث
    search_button = st.button("🚀 ابدأ البحث والتحليل", use_container_width=True)

with col2:
    st.markdown("### 💡 نصائح")
    st.info("""
    **للحصول على أفضل النتائج:**
    
    ✓ كن محدداً في عنوان البحث
    
    ✓ استخدم كلمات مفتاحية واضحة
    
    ✓ تأكد من اتصالك بالإنترنت
    """)

# معالجة البحث
if search_button:
    if not keys_valid:
        st.error("❌ يرجى إدخال مفاتيح API صحيحة أولاً")
    elif not research_topic.strip():
        st.warning("⚠️ يرجى إدخال موضوع البحث")
    else:
        # بدء عملية البحث
        st.markdown("---")
        st.markdown("## 🔄 جاري المعالجة...")
        
        # شريط التقدم
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        try:
            # الخطوة 1: البحث
            status_text.markdown("**الخطوة 1/4:** 🔍 جاري البحث في Google Scholar...")
            progress_bar.progress(10)
            
            search_engine = ScholarSearchEngine(serper_key)
            papers = search_engine.search_google_scholar(
                research_topic,
                num_results=num_papers * 2,  # البحث عن ضعف العدد للتصفية
                year_from=min_year
            )
            
            progress_bar.progress(25)
            
            if not papers:
                st.error("❌ لم يتم العثور على أوراق بحثية. حاول تغيير كلمات البحث.")
                st.stop()
            
            status_text.markdown(f"**الخطوة 1/4:** ✅ تم العثور على {len(papers)} ورقة بحثية")
            time.sleep(0.5)
            
            # الخطوة 2: التصفية
            status_text.markdown("**الخطوة 2/4:** 🔍 جاري تصفية واختيار أفضل الأوراق...")
            progress_bar.progress(35)
            
            # Filter by year
            filtered_papers = search_engine.filter_papers(papers, min_year=min_year)
            
            # Filter by minimum citations
            if min_citations > 0:
                filtered_papers = [p for p in filtered_papers if p['cited_by'] >= min_citations]
                if not filtered_papers:
                    st.warning(f"⚠️ لم يتم العثور على أوراق بحثية بحد أدنى {min_citations} استشهاد. جرب تقليل الحد الأدنى.")
                    st.stop()
            
            # Import journal database and add quality scores
            from modules.journal_database import get_journal_quality_score, is_high_impact_journal
            
            for paper in filtered_papers:
                paper['quality_score'] = get_journal_quality_score(
                    paper['publication_info'],
                    paper['cited_by']
                )
                paper['is_high_impact'], paper['impact_factor'] = is_high_impact_journal(
                    paper['publication_info']
                )
            
            # Sort by quality score and select top papers
            filtered_papers = sorted(filtered_papers, key=lambda x: x['quality_score'], reverse=True)
            selected_papers = filtered_papers[:num_papers]
            
            progress_bar.progress(45)
            status_text.markdown(f"**الخطوة 2/4:** ✅ تم اختيار {len(selected_papers)} أوراق بحثية")
            time.sleep(0.5)
            
            # الخطوة 3: التحليل والتلخيص
            status_text.markdown("**الخطوة 3/4:** 🤖 جاري التحليل والتلخيص باستخدام AI...")
            progress_bar.progress(50)
            
            analyzer = AIAnalyzer(groq_key)
            analyzed_papers = []
            
            for i, paper in enumerate(selected_papers):
                status_text.markdown(f"**الخطوة 3/4:** 🤖 جاري تحليل الورقة {i+1}/{len(selected_papers)}...")
                
                analyzed_paper = analyzer.analyze_paper(paper, language=language)
                analyzed_papers.append(analyzed_paper)
                
                # تحديث شريط التقدم
                progress = 50 + int((i + 1) / len(selected_papers) * 30)
                progress_bar.progress(progress)
                
                # تأخير بسيط لتجنب تجاوز حدود API
                time.sleep(1)
            
            status_text.markdown(f"**الخطوة 3/4:** ✅ تم تحليل جميع الأوراق بنجاح")
            time.sleep(0.5)
            
            # الخطوة 4: إنشاء التقرير
            status_text.markdown("**الخطوة 4/4:** 📝 جاري إنشاء التقرير النهائي...")
            progress_bar.progress(85)
            
            # توليد المقدمة والخاتمة
            introduction = analyzer.generate_introduction(research_topic, len(analyzed_papers), language)
            conclusion = analyzer.identify_research_gaps(analyzed_papers, language)
            
            # إنشاء التقرير
            report_gen = ReportGenerator()
            markdown_path = report_gen.create_markdown_report(
                research_topic,
                introduction,
                analyzed_papers,
                conclusion,
                language
            )
            
            progress_bar.progress(95)
            
            # تحويل إلى PDF (فقط للإنجليزية)
            if language == 'en':
                pdf_path = report_gen.convert_to_pdf(markdown_path, language)
            else:
                # For Arabic, skip PDF due to rendering issues
                pdf_path = None
            
            progress_bar.progress(100)
            status_text.markdown("**✅ اكتمل البحث والتحليل بنجاح!**")
            
            # عرض النتائج
            st.markdown("---")
            st.markdown("## 🎉 النتائج")
            
            # إحصائيات سريعة
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown(f"""
                <div class='metric-card'>
                    <h3 style='color: #1e3a8a; margin: 0;'>{len(analyzed_papers)}</h3>
                    <p style='margin: 0; color: #64748b;'>أوراق بحثية</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                total_citations = sum(p['cited_by'] for p in analyzed_papers)
                st.markdown(f"""
                <div class='metric-card'>
                    <h3 style='color: #10b981; margin: 0;'>{format_number(total_citations)}</h3>
                    <p style='margin: 0; color: #64748b;'>إجمالي الاستشهادات</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                # Filter out None values and non-integer years
                valid_years = [p['year'] for p in analyzed_papers if isinstance(p['year'], int)]
                year_range = f"{min(valid_years)} - {max(valid_years)}" if valid_years else "غير محدد"
                st.markdown(f"""
                <div class='metric-card'>
                    <h3 style='color: #f59e0b; margin: 0;'>{year_range}</h3>
                    <p style='margin: 0; color: #64748b;'>نطاق السنوات</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col4:
                avg_citations = int(total_citations / len(analyzed_papers)) if analyzed_papers else 0
                st.markdown(f"""
                <div class='metric-card'>
                    <h3 style='color: #8b5cf6; margin: 0;'>{format_number(avg_citations)}</h3>
                    <p style='margin: 0; color: #64748b;'>متوسط الاستشهادات</p>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # عرض الأوراق البحثية
            st.markdown("### 📄 الأوراق البحثية المختارة")
            
            for i, paper in enumerate(analyzed_papers, 1):
                with st.expander(f"**{i}. {paper['title']}**", expanded=(i == 1)):
                    col1, col2 = st.columns([3, 1])
                    
                    with col1:
                        st.markdown(f"**المؤلفون:** {paper['authors']}")
                        st.markdown(f"**سنة النشر:** {paper['year']}")
                        st.markdown(f"**عدد الاستشهادات:** {format_number(paper['cited_by'])}")
                    
                    with col2:
                        if paper['link']:
                            st.link_button("🔗 فتح الورقة", paper['link'], use_container_width=True)
                    
                    st.markdown("---")
                    
                    st.markdown("**📝 الملخص:**")
                    st.write(paper['summary'])
                    
                    st.markdown("**💡 أهمية الورقة:**")
                    st.info(paper['importance'])
                    
                    st.markdown("**📚 التوثيق (APA):**")
                    st.markdown(f"""
                    <div class='citation-box'>
                        {paper['citation']}
                    </div>
                    """, unsafe_allow_html=True)
            
            # أزرار التحميل
            st.markdown("---")
            st.markdown("### 💾 تحميل التقرير")
            
            if pdf_path:
                # Both Markdown and PDF available
                col1, col2 = st.columns(2)
                
                with col1:
                    with open(markdown_path, 'r', encoding='utf-8') as f:
                        markdown_content = f.read()
                    
                    st.download_button(
                        label="📥 تحميل التقرير (Markdown)",
                        data=markdown_content,
                        file_name=os.path.basename(markdown_path),
                        mime="text/markdown",
                        use_container_width=True
                    )
                
                with col2:
                    with open(pdf_path, 'rb') as f:
                        pdf_content = f.read()
                    
                    st.download_button(
                        label="📥 تحميل التقرير (PDF)",
                        data=pdf_content,
                        file_name=os.path.basename(pdf_path),
                        mime="application/pdf",
                        use_container_width=True
                    )
            else:
                # Only Markdown available (Arabic reports)
                with open(markdown_path, 'r', encoding='utf-8') as f:
                    markdown_content = f.read()
                
                st.download_button(
                    label="📥 تحميل التقرير (Markdown)",
                    data=markdown_content,
                    file_name=os.path.basename(markdown_path),
                    mime="text/markdown",
                    use_container_width=True
                )
                
                st.info("📝 ملاحظة: تقارير اللغة العربية متوفرة بصيغة Markdown فقط لضمان عرض النصوص بشكل صحيح.")
            
            # حفظ النتائج في session state
            st.session_state['last_search'] = {
                'topic': research_topic,
                'papers': analyzed_papers,
                'markdown_path': markdown_path,
                'pdf_path': pdf_path,
                'timestamp': datetime.now()
            }
            
        except Exception as e:
            st.error(f"❌ حدث خطأ أثناء المعالجة: {str(e)}")
            st.exception(e)

# التذييل
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #94a3b8; padding: 2rem 0;'>
    <p>تم التطوير بواسطة <strong>AI Academic Research Assistant</strong></p>
    <p style='font-size: 0.9rem;'>مدعوم بـ Google Gemini & Serper API</p>
</div>
""", unsafe_allow_html=True)
