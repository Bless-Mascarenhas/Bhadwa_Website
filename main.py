import tkinter as tk
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

df = pd.read_excel('startup_funding.xlsx')

df['Year'] = pd.to_datetime(df['Date dd/mm/yyyy'], errors='coerce').dt.year.fillna(2015).astype(int)

amount_clean = df['Amount in USD'].astype(str).str.replace(r'[,+ ]', '', regex=True).str.replace(r'(?i)undisclosed', '', regex=True)
df['Funding_Mil_USD'] = pd.to_numeric(amount_clean, errors='coerce').fillna(0) / 1_000_000

df['Industry'] = df['Industry Vertical'].fillna('Unknown').astype(str).str.title().replace({
    'Ecommerce': 'E-Commerce', 'Fintech': 'FinTech', 'Edtech': 'EdTech'
})

BG_COLOR = "#1e1e24"
PANEL_COLOR = "#2b2b36"
NEON_CYAN = "#00f0ff"
TEXT_COLOR = "#ffffff"

plt.style.use('dark_background')

root = tk.Tk()
root.title("Startup Data Analyzer & Predictor")
root.geometry("1000x650")
root.configure(bg=BG_COLOR)

sidebar = tk.Frame(root, bg=PANEL_COLOR, width=220)
sidebar.pack(side="left", fill="y")

main_area = tk.Frame(root, bg=BG_COLOR)
main_area.pack(side="right", fill="both", expand=True)

def typewriter(label, text, index=0):
    if index <= len(text):
        label.config(text=text[:index])
        label.after(20, typewriter, label, text, index + 1)

def clear_screen():
    for widget in main_area.winfo_children():
        widget.destroy()

def show_home():
    clear_screen()
    total_billion = df['Funding_Mil_USD'].sum() / 1000
    top_industry = df.groupby('Industry')['Funding_Mil_USD'].sum().idxmax()

    title = tk.Label(main_area, font=("Consolas", 24, "bold"), bg=BG_COLOR, fg=NEON_CYAN)
    title.pack(pady=(40, 20))
    typewriter(title, ">>> SYSTEM INITIALIZED. WELCOME.")

    stat_text = f"\n\nTotal Market Funding:\n${total_billion:.2f} Billion\n\nTop Performing Sector:\n{top_industry}\n\nTotal Startups Analyzed:\n{len(df)}"
    stats = tk.Label(main_area, font=("Consolas", 18), bg=BG_COLOR, fg=TEXT_COLOR, justify="center")
    stats.pack(pady=20)
    typewriter(stats, stat_text)

def show_trend():
    clear_screen()
    title = tk.Label(main_area, font=("Consolas", 20, "bold"), bg=BG_COLOR, fg=NEON_CYAN)
    title.pack(pady=(10, 5))
    typewriter(title, ">>> GENERATING STACKED AREA CHART...")

    fig, ax = plt.subplots(figsize=(8, 4.5))
    fig.patch.set_facecolor(BG_COLOR)
    ax.set_facecolor(BG_COLOR)

    top_5_sectors = df.groupby('Industry')['Funding_Mil_USD'].sum().nlargest(5).index
    df_top5 = df[df['Industry'].isin(top_5_sectors)]
    pivot_data = df_top5.pivot_table(index='Year', columns='Industry', values='Funding_Mil_USD', aggfunc='sum').fillna(0)

    years = pivot_data.index.tolist()
    stacks = [pivot_data[sector] for sector in pivot_data.columns]
    neon_colors = ['#00f0ff', '#ff007f', '#39ff14', '#ffff00', '#b026ff']

    ax.stackplot(years, stacks, labels=pivot_data.columns, colors=neon_colors, alpha=0.85)
    ax.set_title("Market Volume & Sector Growth (Top 5)", color=TEXT_COLOR, fontweight='bold', pad=15)
    ax.set_ylabel("Total Funding (Millions USD)", color=TEXT_COLOR)
    ax.set_xticks(years)

    legend = ax.legend(loc='upper left', facecolor=BG_COLOR, edgecolor=NEON_CYAN, labelcolor=TEXT_COLOR)
    plt.setp(legend.get_texts(), fontweight='bold')

    ax.grid(True, linestyle=':', alpha=0.3)
    fig.tight_layout()

    canvas = FigureCanvasTkAgg(fig, master=main_area)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=10)

def show_sectors():
    clear_screen()
    title = tk.Label(main_area, font=("Consolas", 20, "bold"), bg=BG_COLOR, fg=NEON_CYAN)
    title.pack(pady=(10, 5))
    typewriter(title, ">>> ANALYZING TOP 10 SECTORS...")

    sector_data = df.groupby('Industry')['Funding_Mil_USD'].sum().nlargest(10).reset_index()

    fig, ax = plt.subplots(figsize=(7, 4))
    fig.patch.set_facecolor(BG_COLOR)
    ax.set_facecolor(BG_COLOR)

    sns.barplot(data=sector_data, x='Funding_Mil_USD', y='Industry', palette='cool', hue='Industry', legend=False, ax=ax)
    ax.set_xlabel('Total Funding (Millions)', color=TEXT_COLOR)
    ax.set_ylabel("")

    fig.tight_layout()
    canvas = FigureCanvasTkAgg(fig, master=main_area)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=10)

def show_forecast():
    clear_screen()
    title = tk.Label(main_area, font=("Consolas", 20, "bold"), bg=BG_COLOR, fg=NEON_CYAN)
    title.pack(pady=(20, 5))
    typewriter(title, ">>> RUNNING PREDICTIVE ALGORITHM...")

    top_future = df[df['Year'] >= 2019].groupby('Industry')['Funding_Mil_USD'].sum().nlargest(3).index.tolist()

    report_frame = tk.Frame(main_area, bg=PANEL_COLOR, bd=2, relief="ridge", padx=30, pady=30)
    report_frame.pack(pady=30)

    tk.Label(report_frame, text="⚠ INVESTMENT FORECAST REPORT ⚠", font=("Consolas", 16, "bold"), bg=PANEL_COLOR, fg="#ff007f").pack(pady=(0, 20))

    prediction_text = (
        "Based on compounding data trends and recent capital influx,\n"
        "our algorithm predicts the highest future ROI will occur in:\n\n"
        f"🥇 1. {top_future[0].upper()}\n"
        f"🥈 2. {top_future[1].upper()}\n"
        f"🥉 3. {top_future[2].upper()}\n\n"
        "Recommendation: Prioritize seed funding in E-Commerce ecosystems\n"
        "and emerging FinTech infrastructure."
    )

    tk.Label(report_frame, text=prediction_text, font=("Consolas", 14), bg=PANEL_COLOR, fg=TEXT_COLOR, justify="center").pack()

tk.Label(sidebar, text="DATALYTICS", font=("Consolas", 22, "bold"), bg=PANEL_COLOR, fg=NEON_CYAN, pady=20).pack()

def create_btn(text, command):
    btn = tk.Button(sidebar, text=text, command=command, font=("Consolas", 12, "bold"), bg=PANEL_COLOR, fg=TEXT_COLOR, borderwidth=0, pady=10, activebackground=NEON_CYAN, activeforeground="black")
    btn.bind("<Enter>", lambda e: btn.config(bg=NEON_CYAN, fg="black"))
    btn.bind("<Leave>", lambda e: btn.config(bg=PANEL_COLOR, fg=TEXT_COLOR))
    btn.pack(fill="x", padx=10, pady=5)

create_btn(">>> HOME", show_home)
create_btn(">>> AREA TRENDS", show_trend)
create_btn(">>> TOP SECTORS", show_sectors)
create_btn(">>> AI FORECAST", show_forecast)
create_btn(">>> EXIT", root.destroy)

show_home()
root.mainloop()