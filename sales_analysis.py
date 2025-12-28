
import pandas as pd
import matplotlib.pyplot as plt
import os

def load_data(file_path):
    return pd.read_csv(file_path)

def analyze_sales(data):
    return data.groupby('Region')['Sales'].sum()

def plot_sales(sales_by_region):
    os.makedirs("output", exist_ok=True)

    plt.figure()
    sales_by_region.plot(kind='bar')
    plt.title("Sales by Region")
    plt.xlabel("Region")
    plt.ylabel("Total Sales")
    plt.tight_layout()
    plt.savefig("output/sales_by_region.png")
    plt.show()

def main():
    data = load_data("sales_data.csv")
    sales_summary = analyze_sales(data)
    plot_sales(sales_summary)

if __name__ == "__main__":
    main()
