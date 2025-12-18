# 🎓 Academic Research Assistant

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.29+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![AI](https://img.shields.io/badge/AI-Groq%20Llama%203.3-purple.svg)

**AI-Powered Literature Review Tool for Researchers**

[Features](#features) • [Demo](#demo) • [Installation](#installation) • [Usage](#usage) • [Tech Stack](#tech-stack)

</div>

---

## 📖 Overview

Academic Research Assistant is an intelligent tool that revolutionizes literature reviews by combining **Google Scholar search** with **AI-powered analysis**. It helps researchers discover, analyze, and summarize academic papers in minutes instead of hours.

## ✨ Features

### 🔍 Smart Search
- Automated Google Scholar integration
- Year range filtering (2000-2025)
- Customizable paper count (3-15 papers)
- Real-time search progress

### 🤖 AI-Powered Analysis
- **Bilingual Summaries** (Arabic + English)
- Powered by Groq AI (Llama 3.3 70B)
- Focuses on novelty, contributions, and impact
- 3-4 detailed sentences per language

### 📊 Quality Filtering
- **Citation-based filtering** (minimum citation threshold)
- **High-impact journal prioritization** (40+ top journals)
  - Nature, Science, Cell (IF > 40)
  - IEEE TPAMI, ACL, NeurIPS
  - Lancet, NEJM, JAMA
- Quality scoring system combining citations + journal impact

### 📄 Professional Reports
- **Markdown format** (all languages)
- **PDF format** (English only)
- Includes:
  - Paper summaries
  - APA citations
  - Statistics (total citations, year range)
  - Quality analysis

### 🎨 Modern UI
- Beautiful gradient design
- Real-time progress tracking
- Responsive layout
- Dark/Light theme support

## 🚀 Demo

### Search Interface
![Search Interface](screenshots/search.png)

### Results Display
![Results](screenshots/results.png)

### Generated Report
![Report](screenshots/report.png)

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/academic-research-assistant.git
cd academic-research-assistant
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Set Up API Keys
Create a `.env` file in the project root:
```env
SERPER_API_KEY=your_serper_api_key_here
GROQ_API_KEY=your_groq_api_key_here
```

**Get Your API Keys:**
- **Serper API**: https://serper.dev/ (2,500 free searches)
- **Groq API**: https://console.groq.com/ (Free tier available)

### Step 4: Run the Application
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 💻 Usage

1. **Enter Research Topic**
   - Type your research query in Arabic or English
   - Example: "BERT", "machine learning in healthcare"

2. **Configure Settings** (Sidebar)
   - Year range: 2000-2025
   - Number of papers: 3-15
   - Minimum citations: 0-500
   - Report language: Arabic/English

3. **Start Search**
   - Click "🚀 ابدأ البحث والتحليل"
   - Wait 2-5 minutes for processing

4. **Review Results**
   - View paper summaries
   - Check citation counts
   - Read AI-generated insights

5. **Download Reports**
   - Markdown format (all languages)
   - PDF format (English only)

## 🛠️ Tech Stack

### Backend
- **Python 3.8+**
- **Streamlit** - Web framework
- **Groq AI** - LLM for summaries (Llama 3.3 70B)
- **Serper API** - Google Scholar search

### Libraries
| Library | Purpose |
|---------|---------|
| `streamlit` | Web UI framework |
| `groq` | AI model integration |
| `requests` | API communication |
| `reportlab` | PDF generation |
| `python-dotenv` | Environment management |
| `beautifulsoup4` | HTML parsing |

### Architecture
```
┌─────────────┐
│   Streamlit │  ← User Interface
│     UI      │
└──────┬──────┘
       │
       ├─────────────────┬─────────────────┐
       │                 │                 │
┌──────▼──────┐  ┌──────▼──────┐  ┌──────▼──────┐
│   Search    │  │     AI      │  │   Report    │
│   Engine    │  │  Analyzer   │  │  Generator  │
└──────┬──────┘  └──────┬──────┘  └──────┬──────┘
       │                 │                 │
┌──────▼──────┐  ┌──────▼──────┐  ┌──────▼──────┐
│ Serper API  │  │  Groq API   │  │  PDF/MD     │
└─────────────┘  └─────────────┘  └─────────────┘
```

## 📁 Project Structure

```
academic-research-assistant/
├── app.py                      # Main Streamlit application
├── modules/
│   ├── search_engine.py       # Google Scholar integration
│   ├── ai_analyzer.py         # Groq AI summaries
│   ├── report_generator.py    # Report creation
│   ├── journal_database.py    # High-impact journals list
│   └── utils.py               # Helper functions
├── requirements.txt           # Python dependencies
├── .env                       # API keys (not in repo)
├── .gitignore                # Git ignore rules
└── README.md                 # This file
```

## 🎯 Key Features Explained

### 1. Quality Scoring System
Papers are ranked by a quality score (0-100):
- **Citation Score** (0-50 points): Based on citation count
- **Journal Score** (0-50 points): Based on journal impact factor

### 2. High-Impact Journal Database
Includes 40+ top journals across fields:
- **Multidisciplinary**: Nature (IF: 50.5), Science (IF: 47.7)
- **AI/ML**: IEEE TPAMI (IF: 24.3), NeurIPS, ICML
- **Medicine**: Lancet (IF: 98.4), NEJM (IF: 91.2)
- **And many more...**

### 3. Bilingual AI Summaries
Each summary includes:
- Research problem addressed
- Novel contributions
- Key findings
- Impact on the field

## 🔧 Configuration

### Environment Variables
```env
SERPER_API_KEY=your_key    # Required for search
GROQ_API_KEY=your_key      # Required for AI summaries
```

### Customization
Edit `modules/journal_database.py` to:
- Add more journals
- Update impact factors
- Adjust quality scoring

## 📊 Performance

- **Search Time**: 10-30 seconds
- **AI Analysis**: 1-3 minutes (7 papers)
- **Report Generation**: 5-10 seconds
- **Total Time**: 2-5 minutes average

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Groq** for free AI API access
- **Serper** for Google Scholar API
- **Streamlit** for amazing web framework
- Open-source community for inspiration

## 📧 Contact

- **Author**: [Rahma Ezzat]
- **Email**: [rahmaezzat064@gmail.com]
- **LinkedIn**: [https://www.linkedin.com/in/rahma-ezzat-580609236/]


## 🌟 Star History

If you find this project useful, please consider giving it a star ⭐

---

<div align="center">

**Made with ❤️ for the Research Community**

[Report Bug](https://github.com/yourusername/academic-research-assistant/issues) • [Request Feature](https://github.com/yourusername/academic-research-assistant/issues)

</div>

