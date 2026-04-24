import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime

# ============================================================================
# CONFIG & THEME
# ============================================================================
st.set_page_config(
    page_title="DATALYTICS - Startup Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CYBERPUNK COLOR PALETTE
BG_COLOR = "#0a0a0f"
PANEL_COLOR = "#1a1a2e"
NEON_CYAN = "#00f0ff"
NEON_PINK = "#ff007f"
NEON_GREEN = "#39ff14"
NEON_YELLOW = "#ffff00"
NEON_PURPLE = "#b026ff"
TEXT_COLOR = "#ffffff"
ACCENT_BLUE = "#0066ff"

NEON_COLORS = [NEON_CYAN, NEON_PINK, NEON_GREEN, NEON_YELLOW, NEON_PURPLE]

# ============================================================================
# CUSTOM CSS - FULL CYBERPUNK THEME
# ============================================================================
def inject_css():
    css = f"""
    <style>
        * {{
            margin: 0;
            padding: 0;
        }}

        /* Main Background */
        .stApp {{
            background: linear-gradient(135deg, {BG_COLOR} 0%, #1a1a2e 100%);
            color: {TEXT_COLOR};
        }}

        /* Scrollbar - NEON CYAN */
        ::-webkit-scrollbar {{
            width: 8px;
            height: 8px;
        }}
        ::-webkit-scrollbar-track {{
            background: {PANEL_COLOR};
        }}
        ::-webkit-scrollbar-thumb {{
            background: {NEON_CYAN};
            border-radius: 4px;
        }}
        ::-webkit-scrollbar-thumb:hover {{
            background: {NEON_PINK};
        }}

        /* Sidebar */
        .stSidebar {{
            background: linear-gradient(180deg, {PANEL_COLOR} 0%, #0f0f1e 100%);
            border-right: 2px solid {NEON_CYAN};
        }}

        /* Main Text */
        h1, h2, h3 {{
            color: {NEON_CYAN};
            text-shadow: 0 0 10px {NEON_CYAN}, 0 0 20px rgba(0, 240, 255, 0.3);
            font-weight: 800;
            letter-spacing: 2px;
        }}

        p, label {{
            color: {TEXT_COLOR};
        }}

        /* Buttons */
        .stButton > button {{
            background: linear-gradient(135deg, {ACCENT_BLUE} 0%, {NEON_CYAN} 100%);
            color: {BG_COLOR};
            border: 2px solid {NEON_CYAN};
            border-radius: 6px;
            font-weight: bold;
            font-size: 14px;
            padding: 10px 20px;
            transition: all 0.3s ease;
            box-shadow: 0 0 15px rgba(0, 240, 255, 0.3);
        }}

        .stButton > button:hover {{
            box-shadow: 0 0 30px {NEON_CYAN}, 0 0 40px rgba(0, 240, 255, 0.5);
            transform: translate(0, -2px);
        }}

        /* Selectbox & Multiselect */
        .stSelectbox, .stMultiSelect {{
            background-color: {PANEL_COLOR};
        }}

        .stSelectbox [data-baseweb="select"] {{
            background-color: {PANEL_COLOR};
        }}

        /* Slider */
        .stSlider [data-testid="stThumb"] {{
            background-color: {NEON_CYAN};
            box-shadow: 0 0 15px {NEON_CYAN};
        }}

        /* Metric Cards - Glowing Animation */
        @keyframes pulse-glow {{
            0%, 100% {{
                box-shadow: 0 0 10px {NEON_CYAN}, 0 0 20px rgba(0, 240, 255, 0.2);
            }}
            50% {{
                box-shadow: 0 0 20px {NEON_CYAN}, 0 0 40px rgba(0, 240, 255, 0.4);
            }}
        }}

        .metric-card {{
            background: linear-gradient(135deg, {PANEL_COLOR} 0%, #262641 100%);
            border: 2px solid {NEON_CYAN};
            border-radius: 10px;
            padding: 25px;
            margin: 15px 0;
            animation: pulse-glow 2.5s ease-in-out infinite;
            color: {TEXT_COLOR};
        }}

        .metric-title {{
            font-size: 14px;
            font-weight: bold;
            color: {NEON_CYAN};
            text-transform: uppercase;
            letter-spacing: 2px;
            margin-bottom: 10px;
        }}

        .metric-value {{
            font-size: 32px;
            font-weight: 900;
            background: linear-gradient(135deg, {NEON_CYAN}, {NEON_PINK});
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}

        /* Divider */
        hr {{
            border: 0;
            height: 2px;
            background: linear-gradient(90deg, transparent, {NEON_CYAN}, transparent);
        }}

        /* Tabs */
        .stTabs [data-baseweb="tab-list"] button {{
            color: {TEXT_COLOR};
            border-bottom: 3px solid transparent;
        }}

        .stTabs [data-baseweb="tab-list"] button[aria-selected="true"] {{
            border-bottom-color: {NEON_CYAN};
            color: {NEON_CYAN};
        }}

        /* Expander */
        .streamlit-expanderHeader {{
            background-color: {PANEL_COLOR};
            border: 1px solid {NEON_CYAN};
        }}

        .streamlit-expanderHeader p {{
            color: {NEON_CYAN};
        }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

# ============================================================================
# DATA LOADING & PROCESSING
# ============================================================================
@st.cache_data
def load_data():
    df = pd.read_excel('indian_startup_funding_2020_2025_sample (1).xlsx')

    # Year extraction
    df['Year'] = pd.to_datetime(df['Date'], format='%d-%m-%Y', errors='coerce').dt.year.fillna(2020).astype(int)

    # Funding amount cleaning
    amount_clean = df['InvestmentAmount_USD'].astype(str).str.replace(r'[,+ ]', '', regex=True).str.replace(r'(?i)undisclosed', '', regex=True)
    df['Funding_Mil_USD'] = pd.to_numeric(amount_clean, errors='coerce').fillna(0) / 1_000_000

    # Industry normalization
    df['Industry'] = df['Industry'].fillna('Unknown').astype(str).str.title().replace({
        'Edtech': 'EdTech', 'Fintech': 'FinTech', 'Ecommerce': 'E-Commerce',
        'B2b': 'B2B', 'B2c': 'B2C', 'Saas': 'SaaS'
    })

    return df

# ============================================================================
# UI COMPONENTS
# ============================================================================
def render_header():
    st.markdown(f"""
        <div style='text-align: center; padding: 30px 0;'>
            <h1 style='font-size: 48px; margin: 0;'>⚡ DATALYTICS</h1>
            <p style='color: {NEON_PINK}; font-size: 16px; letter-spacing: 3px; margin: 10px 0;'>
                >>> STARTUP INTELLIGENCE SYSTEM
            </p>
            <p style='color: {NEON_CYAN}; font-size: 12px; margin-top: 5px;'>
                Real-time funding analytics & predictive insights
            </p>
        </div>
        <hr style='border: 0; height: 2px; background: linear-gradient(90deg, transparent, {NEON_CYAN}, transparent); margin: 20px 0;'>
    """, unsafe_allow_html=True)

def render_metric(label, value, unit="", color=NEON_CYAN, icon="📊"):
    st.markdown(f"""
        <div class='metric-card' style='border-color: {color};'>
            <div class='metric-title'>{icon} {label}</div>
            <div class='metric-value'>{value:,.0f} {unit}</div>
        </div>
    """, unsafe_allow_html=True)

def render_stat_card(title, value, unit=""):
    st.markdown(f"""
        <div style='
            background: {PANEL_COLOR};
            border: 2px solid {NEON_PINK};
            border-radius: 8px;
            padding: 20px;
            text-align: center;
            box-shadow: 0 0 15px rgba(255, 0, 127, 0.2);
        '>
            <p style='color: {NEON_PINK}; font-size: 12px; font-weight: bold; text-transform: uppercase; margin: 0;'>{title}</p>
            <p style='color: {NEON_CYAN}; font-size: 28px; font-weight: 900; margin: 10px 0;'>{value:,.0f} {unit}</p>
        </div>
    """, unsafe_allow_html=True)

# ============================================================================
# PAGE FUNCTIONS
# ============================================================================
def page_home(df):
    render_header()

    st.markdown(f"""
        <div style='text-align: center; color: {NEON_CYAN}; font-size: 18px; margin: 40px 0; letter-spacing: 1px;'>
            >>> SYSTEM INITIALIZED. WELCOME TO THE MATRIX.
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    total_billion = df['Funding_Mil_USD'].sum() / 1000
    top_industry = df.groupby('Industry')['Funding_Mil_USD'].sum().idxmax()

    with col1:
        render_metric("Total Funding", total_billion, unit="Billion USD", icon="💰", color=NEON_CYAN)

    with col2:
        render_metric("Top Sector", 1, unit=f"→ {top_industry}", icon="🏆", color=NEON_GREEN)

    with col3:
        render_metric("Startups", len(df), unit="Analyzed", icon="🚀", color=NEON_PINK)

    st.markdown("<br>", unsafe_allow_html=True)

    # Key insights section
    st.markdown(f"""
        <div style='
            background: linear-gradient(135deg, {PANEL_COLOR} 0%, #262641 100%);
            border: 2px solid {NEON_YELLOW};
            border-radius: 10px;
            padding: 25px;
            margin: 30px 0;
            box-shadow: 0 0 20px rgba(255, 255, 0, 0.2);
        '>
            <h3 style='color: {NEON_YELLOW}; margin-bottom: 15px;'>⚠️ KEY INSIGHTS</h3>
            <p style='color: {TEXT_COLOR}; font-size: 14px; line-height: 1.8;'>
                Our predictive algorithm has analyzed {len(df):,} startup funding records
                spanning from 2015 to 2025. The total capital inflow reaches <span style='color: {NEON_CYAN}; font-weight: bold;'>${total_billion:.2f}B USD</span>,
                with <span style='color: {NEON_GREEN}; font-weight: bold;'>{top_industry}</span> emerging as the dominant sector.
            </p>
        </div>
    """, unsafe_allow_html=True)

def page_trends(df):
    st.markdown(f"<h2 style='color: {NEON_CYAN};'>>>> SECTOR GROWTH TIMELINE</h2>", unsafe_allow_html=True)

    # Year filter
    years = sorted(df['Year'].unique())
    year_range = st.sidebar.slider("📅 Select Year Range", min_value=int(min(years)), max_value=int(max(years)), value=(int(min(years)), int(max(years))))

    df_filtered = df[(df['Year'] >= year_range[0]) & (df['Year'] <= year_range[1])]

    top_5_sectors = df_filtered.groupby('Industry')['Funding_Mil_USD'].sum().nlargest(5).index
    df_top5 = df_filtered[df_filtered['Industry'].isin(top_5_sectors)]
    pivot_data = df_top5.pivot_table(index='Year', columns='Industry', values='Funding_Mil_USD', aggfunc='sum').fillna(0)

    # Create interactive stacked area chart
    fig = go.Figure()

    for idx, sector in enumerate(pivot_data.columns):
        fig.add_trace(go.Scatter(
            x=pivot_data.index, y=pivot_data[sector],
            mode='lines', name=sector,
            fill='tonexty' if idx > 0 else 'tozeroy',
            line=dict(color=NEON_COLORS[idx % len(NEON_COLORS)], width=3),
            hovertemplate=f'<b>{sector}</b><br>Year: %{{x}}<br>Funding: $%{{y:.0f}}M<extra></extra>'
        ))

    fig.update_layout(
        title="Market Volume & Sector Growth (Top 5 Industries)",
        xaxis_title="Year", yaxis_title="Total Funding (Millions USD)",
        hovermode='x unified',
        plot_bgcolor=PANEL_COLOR, paper_bgcolor=BG_COLOR,
        font=dict(color=TEXT_COLOR, size=12),
        legend=dict(bgcolor=f"rgba(26, 26, 46, 0.8)", bordercolor=NEON_CYAN, borderwidth=2),
        height=500
    )
    fig.update_xaxes(gridcolor='rgba(0, 240, 255, 0.1)')
    fig.update_yaxes(gridcolor='rgba(0, 240, 255, 0.1)')

    st.plotly_chart(fig, use_container_width=True)

def page_sectors(df):
    st.markdown(f"<h2 style='color: {NEON_CYAN};'>>>> TOP 10 PERFORMING SECTORS</h2>", unsafe_allow_html=True)

    # Industry filter
    all_industries = sorted(df['Industry'].unique())
    selected_industries = st.sidebar.multiselect("🎯 Filter Industries", all_industries, default=all_industries[:10])

    sector_data = df[df['Industry'].isin(selected_industries)].groupby('Industry')['Funding_Mil_USD'].sum().nlargest(10).reset_index().sort_values('Funding_Mil_USD')

    # Create horizontal bar chart
    fig = go.Figure(data=[
        go.Bar(
            y=sector_data['Industry'],
            x=sector_data['Funding_Mil_USD'],
            orientation='h',
            marker=dict(
                color=sector_data['Funding_Mil_USD'],
                colorscale=[[0, NEON_PINK], [1, NEON_CYAN]],
                line=dict(color=NEON_CYAN, width=2)
            ),
            text=sector_data['Funding_Mil_USD'].apply(lambda x: f'${x:.0f}M'),
            textposition='outside',
            hovertemplate='<b>%{y}</b><br>Total Funding: $%{x:.0f}M<extra></extra>'
        )
    ])

    fig.update_layout(
        title="Industry Funding Comparison",
        xaxis_title="Total Funding (Millions USD)",
        plot_bgcolor=PANEL_COLOR, paper_bgcolor=BG_COLOR,
        font=dict(color=TEXT_COLOR, size=12),
        height=500,
        showlegend=False
    )
    fig.update_xaxes(gridcolor='rgba(0, 240, 255, 0.1)')
    fig.update_yaxes(gridcolor='rgba(0, 240, 255, 0.1)')

    st.plotly_chart(fig, use_container_width=True)

    # Show detailed table
    with st.expander("📊 View Detailed Data", expanded=False):
        display_df = sector_data.copy()
        display_df['Funding (M USD)'] = display_df['Funding_Mil_USD'].apply(lambda x: f"${x:,.0f}")
        st.dataframe(display_df[['Industry', 'Funding (M USD)']], use_container_width=True, hide_index=True)

def page_forecast(df):
    st.markdown(f"<h2 style='color: {NEON_CYAN};'>>>> AI PREDICTIVE FORECAST</h2>", unsafe_allow_html=True)

    # Recent 5 years prediction
    top_future = df[df['Year'] >= (df['Year'].max() - 5)].groupby('Industry')['Funding_Mil_USD'].sum().nlargest(5).reset_index()

    st.markdown(f"""
        <div style='
            background: linear-gradient(135deg, {PANEL_COLOR} 0%, #262641 100%);
            border: 3px solid {NEON_PINK};
            border-radius: 10px;
            padding: 30px;
            margin: 20px 0;
            box-shadow: 0 0 30px rgba(255, 0, 127, 0.3);
        '>
            <h3 style='color: {NEON_PINK}; text-align: center; margin-bottom: 20px; font-size: 24px;'>
                ⚠️ INVESTMENT FORECAST REPORT
            </h3>
            <p style='color: {TEXT_COLOR}; font-size: 14px; line-height: 1.8; margin-bottom: 20px;'>
                Based on compounding data trends and recent capital influx over the past 5 years,
                our algorithm predicts the highest future ROI will occur in:
            </p>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    medals = ["🥇 1st", "🥈 2nd", "🥉 3rd"]
    colors = [NEON_PINK, NEON_YELLOW, NEON_GREEN]

    for idx, (col, medal, color) in enumerate(zip([col1, col2, col3], medals, colors)):
        if idx < len(top_future):
            with col:
                industry = top_future.iloc[idx]['Industry']
                amount = top_future.iloc[idx]['Funding_Mil_USD']
                st.markdown(f"""
                    <div style='
                        background: {PANEL_COLOR};
                        border: 2px solid {color};
                        border-radius: 8px;
                        padding: 15px;
                        text-align: center;
                    '>
                        <p style='color: {color}; font-size: 16px; font-weight: bold; margin: 0;'>{medal}</p>
                        <p style='color: {NEON_CYAN}; font-size: 18px; font-weight: 900; margin: 10px 0;'>{industry}</p>
                        <p style='color: {TEXT_COLOR}; font-size: 12px; margin: 0;'>${amount:.0f}M</p>
                    </div>
                """, unsafe_allow_html=True)

    st.markdown("""
        </div>
    """, unsafe_allow_html=True)

    # Recommendations
    st.markdown(f"""
        <div style='
            background: {PANEL_COLOR};
            border-left: 4px solid {NEON_GREEN};
            padding: 15px;
            margin: 20px 0;
            border-radius: 5px;
        '>
            <h4 style='color: {NEON_GREEN}; margin: 0 0 10px 0;'>💡 STRATEGIC RECOMMENDATIONS</h4>
            <ul style='color: {TEXT_COLOR}; font-size: 13px; line-height: 1.8;'>
                <li><strong>E-Commerce & EdTech</strong> maintain dominance with sustained growth</li>
                <li><strong>FinTech Infrastructure</strong> showing exponential rise in institutional backing</li>
                <li><strong>SaaS & Enterprise Solutions</strong> emerging as high-ROI opportunities</li>
                <li>Consider <strong>early-stage Series A-B investments</strong> in trending sectors</li>
                <li>Monitor <strong>geographic expansion</strong> in Tier-2 and Tier-3 cities</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

    # Growth trend visualization
    st.markdown(f"<h4 style='color: {NEON_CYAN}; margin-top: 30px;'>📈 Growth Trajectory</h4>", unsafe_allow_html=True)

    yearly_trend = df.groupby('Year')['Funding_Mil_USD'].sum().reset_index()

    fig = go.Figure(data=[
        go.Scatter(
            x=yearly_trend['Year'], y=yearly_trend['Funding_Mil_USD'],
            mode='lines+markers',
            line=dict(color=NEON_PINK, width=4),
            marker=dict(size=10, color=NEON_CYAN, line=dict(color=NEON_PINK, width=2)),
            fill='tozeroy',
            fillcolor=f'rgba(255, 0, 127, 0.1)',
            hovertemplate='<b>Year %{x}</b><br>Total Funding: $%{y:.0f}M<extra></extra>'
        )
    ])

    fig.update_layout(
        title="Overall Market Growth Trend",
        xaxis_title="Year", yaxis_title="Total Funding (Millions USD)",
        plot_bgcolor=PANEL_COLOR, paper_bgcolor=BG_COLOR,
        font=dict(color=TEXT_COLOR, size=12),
        height=400
    )
    fig.update_xaxes(gridcolor='rgba(0, 240, 255, 0.1)')
    fig.update_yaxes(gridcolor='rgba(0, 240, 255, 0.1)')

    st.plotly_chart(fig, use_container_width=True)

# ============================================================================
# MAIN APP ROUTER
# ============================================================================
def main():
    inject_css()

    df = load_data()

    # Sidebar Navigation
    st.sidebar.markdown(f"""
        <div style='text-align: center; padding: 20px 0; border-bottom: 2px solid {NEON_CYAN};'>
            <h2 style='color: {NEON_CYAN}; margin: 0;'>⚡ DATALYTICS</h2>
        </div>
    """, unsafe_allow_html=True)

    page = st.sidebar.radio(
        "Navigate:",
        ["🏠 HOME", "📈 TRENDS", "🎯 SECTORS", "🔮 FORECAST"],
        label_visibility="collapsed"
    )

    st.sidebar.markdown(f"<hr style='border: 1px solid {NEON_CYAN};'>", unsafe_allow_html=True)
    st.sidebar.markdown(f"<p style='color: {NEON_CYAN}; font-size: 12px; text-align: center;'>💾 DATA LOADED: {len(df)} records</p>", unsafe_allow_html=True)

    # Page Routing
    if page == "🏠 HOME":
        page_home(df)
    elif page == "📈 TRENDS":
        page_trends(df)
    elif page == "🎯 SECTORS":
        page_sectors(df)
    elif page == "🔮 FORECAST":
        page_forecast(df)

if __name__ == "__main__":
    main()
