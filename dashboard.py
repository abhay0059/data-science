from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "sales_dataset.xlsx"
OUTPUT_DIR = BASE_DIR / "dashboard_output"
ASSETS_DIR = BASE_DIR / "assets"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
ASSETS_DIR.mkdir(parents=True, exist_ok=True)


def plot_sales_by_category(df: pd.DataFrame, output_path: Path) -> None:
    sales_by_category = df.groupby("Product_Category")["Final_Sales"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    sns.barplot(x=sales_by_category.values, y=sales_by_category.index, palette="Set2", ax=ax)
    ax.set_title("Sales by Product Category")
    ax.set_xlabel("Sales Amount")
    ax.set_ylabel("Category")
    for container in ax.containers:
        ax.bar_label(container, fmt="%.0f", padding=3, fontsize=8)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def plot_sales_by_payment(df: pd.DataFrame, output_path: Path) -> None:
    sales_by_payment = df.groupby("Payment_Method")["Final_Sales"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    sns.barplot(x=sales_by_payment.index, y=sales_by_payment.values, palette="viridis", ax=ax)
    ax.set_title("Sales by Payment Method")
    ax.set_xlabel("Payment Method")
    ax.set_ylabel("Sales Amount")
    ax.tick_params(axis="x", rotation=25)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def plot_age_band_sales(df: pd.DataFrame, output_path: Path) -> None:
    bins = [17, 25, 35, 45, 55, 70]
    labels = ["18-25", "26-35", "36-45", "46-55", "56+"]
    age_band = pd.cut(df["Customer_Age"], bins=bins, labels=labels, include_lowest=True)
    age_sales = df.assign(Age_Band=age_band).groupby("Age_Band")["Final_Sales"].sum()
    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    sns.lineplot(x=age_sales.index, y=age_sales.values, marker="o", linewidth=2.2, color="#1f77b4", ax=ax)
    ax.set_title("Sales by Age Group")
    ax.set_xlabel("Customer Age Group")
    ax.set_ylabel("Sales Amount")
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def plot_rating_distribution(df: pd.DataFrame, output_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    sns.histplot(df["Customer_Rating"], bins=5, kde=True, color="#ff7f0e", ax=ax)
    ax.set_title("Customer Rating Distribution")
    ax.set_xlabel("Customer Rating")
    ax.set_ylabel("Count")
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(fig)


def build_dashboard() -> None:
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    df = pd.read_excel(DATA_PATH)

    total_sales = np.round(df["Final_Sales"].sum(), 2)
    total_profit = np.round(df["Profit"].sum(), 2)
    avg_order_value = np.round(df["Final_Sales"].mean(), 2)
    avg_rating = np.round(df["Customer_Rating"].mean(), 2)
    top_category = df["Product_Category"].value_counts().idxmax()
    top_payment = df["Payment_Method"].value_counts().idxmax()

    chart_paths = {
        "category": ASSETS_DIR / "sales_by_category.png",
        "payment": ASSETS_DIR / "sales_by_payment.png",
        "age": ASSETS_DIR / "sales_by_age.png",
        "rating": ASSETS_DIR / "rating_distribution.png",
    }

    plot_sales_by_category(df, chart_paths["category"])
    plot_sales_by_payment(df, chart_paths["payment"])
    plot_age_band_sales(df, chart_paths["age"])
    plot_rating_distribution(df, chart_paths["rating"])

    html = f"""<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\" />
  <title>Sales Dashboard</title>
  <link rel=\"stylesheet\" href=\"styles.css\" />
</head>
<body>
  <div class=\"page\">
    <header class=\"hero\">
      <div>
        <p class=\"eyebrow\">Business Intelligence Dashboard</p>
        <h1>Sales Performance Overview</h1>
        <p class=\"subtitle\">Interactive insights generated from your sales dataset using NumPy, Pandas, Matplotlib and Seaborn.</p>
      </div>
    </header>

    <section class=\"stats-grid\">
      <article class=\"stat-card\">
        <h3>Total Sales</h3>
        <p>${total_sales:,.2f}</p>
      </article>
      <article class=\"stat-card\">
        <h3>Total Profit</h3>
        <p>${total_profit:,.2f}</p>
      </article>
      <article class=\"stat-card\">
        <h3>Average Order Value</h3>
        <p>${avg_order_value:,.2f}</p>
      </article>
      <article class=\"stat-card\">
        <h3>Average Rating</h3>
        <p>{avg_rating:.1f}/5</p>
      </article>
    </section>

    <section class=\"insights\">
      <div class=\"insight-pill\">Top Category: {top_category}</div>
      <div class=\"insight-pill\">Preferred Payment: {top_payment}</div>
    </section>

    <section class=\"chart-grid\">
      <article class=\"card\">
        <img src=\"assets/sales_by_category.png\" alt=\"Sales by product category chart\" />
      </article>
      <article class=\"card\">
        <img src=\"assets/sales_by_payment.png\" alt=\"Sales by payment method chart\" />
      </article>
      <article class=\"card\">
        <img src=\"assets/sales_by_age.png\" alt=\"Sales by age group chart\" />
      </article>
      <article class=\"card\">
        <img src=\"assets/rating_distribution.png\" alt=\"Customer rating distribution chart\" />
      </article>
    </section>
  </div>
</body>
</html>
"""

    (BASE_DIR / "index.html").write_text(html, encoding="utf-8")
    print("Dashboard generated successfully at", BASE_DIR / "index.html")


if __name__ == "__main__":
    sns.set_theme(style="whitegrid")
    build_dashboard()
