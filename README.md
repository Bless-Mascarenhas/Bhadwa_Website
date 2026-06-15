# ⚡ DATALYTICS - Startup Intelligence Dashboard

A cyberpunk-themed **Streamlit web application** for analyzing Indian startup funding data with real-time analytics, interactive visualizations, and AI-powered forecasting.

![Cyberpunk Dark Theme](https://img.shields.io/badge/Theme-Cyberpunk%20Dark-00f0ff?style=flat-square)
![Built with Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-FF4B4B?style=flat-square)
![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776ab?style=flat-square)

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd path/to/Startup_Funding_Analysis
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

4. **Open in your browser:**
   - The app will automatically open at `http://localhost:8501`
   - If not, manually navigate to that URL

## 🎨 Features

### 🏠 HOME - Dashboard Overview
- **Total Funding**: Aggregate capital across all startups
- **Top Sector**: Highest-funded industry vertical
- **Startups Count**: Total analyzed records
- **Key Insights**: Market analysis summary

### 📈 TRENDS - Sector Growth Timeline
- **Stacked Area Chart**: Top 5 sectors by year
- **Year Range Filter**: Analyze specific time periods
- **Interactive Hover**: Detailed funding information
- **Trend Analysis**: Identify growth patterns

### 🎯 SECTORS - Industry Performance
- **Top 10 Industries**: Ranked by total funding
- **Industry Filter**: Multi-select to customize view
- **Bar Chart**: Visual funding comparison
- **Data Table**: Detailed breakdown available

### 🔮 FORECAST - AI Predictions
- **Top 3 Predictions**: Industries with highest future ROI
- **Growth Trajectory**: Overall market trend visualization
- **Strategic Recommendations**: Investment insights
- **5-Year Analysis**: Based on recent funding trends

## 🎨 Design Highlights

### Cyberpunk Aesthetic
- **Dark Theme**: `#0a0a0f` background with `#1a1a2e` panels
- **Neon Palette**: 
  - Cyan: `#00f0ff` (Primary)
  - Pink: `#ff007f` (Accents)
  - Green: `#39ff14` (Success)
  - Yellow: `#ffff00` (Warnings)
  - Purple: `#b026ff` (Secondary)

### Interactive Elements
- **Animated Metric Cards**: Pulsing glow effect
- **Custom Scrollbar**: Neon cyan styling
- **Gradient Text**: Multi-color typography
- **Hover Effects**: Smooth transitions
- **Box Shadows**: Glowing neon effects

## 📊 Data Structure

The app expects an Excel file named:
```
indian_startup_funding_2020_2025_sample (1).xlsx
```

**Required Columns:**
- `Date dd/mm/yyyy` - Funding date
- `Amount in USD` - Funding amount (supports various formats)
- `Industry Vertical` - Industry classification

**Auto-Generated Columns:**
- `Year` - Extracted from date
- `Funding_Mil_USD` - Cleaned and converted to millions
- `Industry` - Standardized industry names

## 🔧 Technical Stack

| Component | Technology |
|-----------|------------|
| **Frontend** | Streamlit 1.40+ |
| **Data Processing** | Pandas 2.2+ |
| **Visualizations** | Plotly 5.24+ |
| **Data Source** | Excel (openpyxl) |
| **Styling** | Custom CSS + HTML |

## 📝 Configuration

The app auto-configures Streamlit with:
- **Page**: Wide layout for better visualization
- **Sidebar**: Expanded by default
- **Theme**: Dark mode (inherits from CSS)
- **Icon**: ⚡

To customize, edit `st.set_page_config()` in `app.py`

## 🚢 Deployment

### Local Server
```bash
streamlit run app.py
```

### Streamlit Cloud
1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Deploy from your repository
4. Share the public URL

### Docker (Optional)
Create a `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8501

CMD ["streamlit", "run", "app.py"]
```

Run with:
```bash
docker build -t datalytics .
docker run -p 8501:8501 datalytics
```

## 📈 Performance Tips

- **Caching**: Data is cached automatically with `@st.cache_data`
- **Filtering**: Use sidebar filters to reduce data volume
- **Lazy Loading**: Expanders prevent unnecessary renders

## 🐛 Troubleshooting

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

### Excel File Not Found
- Ensure the Excel file is in the same directory as `app.py`
- Check the filename matches exactly

### Dependencies Issues
```bash
pip install --upgrade -r requirements.txt
```

## 📧 Support

For issues or suggestions, check the code comments or modify the CSS in the `inject_css()` function.

---

**Made with 🚀 Cyberpunk Energy** | Built on Streamlit | Powered by Data
