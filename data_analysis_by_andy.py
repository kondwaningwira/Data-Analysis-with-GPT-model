"""
Data Analysis by Andy
---------------------
A simple Python data analysis assistant for GitHub projects.

What it does:
- Loads CSV or Excel files
- Shows dataset overview
- Checks missing values and duplicates
- Generates descriptive statistics
- Creates basic visualizations
- Exports a short analysis report

Author: Andy Ngwira
"""

import argparse
from pathlib import Path
from typing import Optional

import matplotlib.pyplot as plt
import pandas as pd


class DataAnalysisByAndy:
    """A lightweight data analysis helper for CSV and Excel datasets."""

    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.data: Optional[pd.DataFrame] = None

    def load_data(self) -> pd.DataFrame:
        """Load a CSV or Excel file into a pandas DataFrame."""
        if not self.file_path.exists():
            raise FileNotFoundError(f"File not found: {self.file_path}")

        if self.file_path.suffix.lower() == ".csv":
            self.data = pd.read_csv(self.file_path)
        elif self.file_path.suffix.lower() in [".xlsx", ".xls"]:
            self.data = pd.read_excel(self.file_path)
        else:
            raise ValueError("Unsupported file type. Please use CSV or Excel files.")

        return self.data

    def dataset_overview(self) -> str:
        """Return a simple overview of the dataset."""
        if self.data is None:
            raise ValueError("No data loaded. Run load_data() first.")

        overview = []
        overview.append("DATASET OVERVIEW")
        overview.append("=" * 50)
        overview.append(f"Rows: {self.data.shape[0]}")
        overview.append(f"Columns: {self.data.shape[1]}")
        overview.append("\nColumn Names:")
        overview.extend([f"- {col}" for col in self.data.columns])
        overview.append("\nData Types:")
        overview.append(str(self.data.dtypes))

        return "\n".join(overview)

    def missing_values_report(self) -> str:
        """Return missing values count and percentage for each column."""
        if self.data is None:
            raise ValueError("No data loaded. Run load_data() first.")

        missing_count = self.data.isnull().sum()
        missing_percent = (missing_count / len(self.data)) * 100

        report = pd.DataFrame({
            "Missing Values": missing_count,
            "Missing Percentage": missing_percent.round(2)
        })

        return "MISSING VALUES REPORT\n" + "=" * 50 + "\n" + str(report)

    def duplicate_report(self) -> str:
        """Return duplicate row count."""
        if self.data is None:
            raise ValueError("No data loaded. Run load_data() first.")

        duplicate_count = self.data.duplicated().sum()
        return f"DUPLICATE ROWS\n{'=' * 50}\nDuplicate rows found: {duplicate_count}"

    def descriptive_statistics(self) -> str:
        """Return descriptive statistics for numeric columns."""
        if self.data is None:
            raise ValueError("No data loaded. Run load_data() first.")

        numeric_data = self.data.select_dtypes(include="number")
        if numeric_data.empty:
            return "No numeric columns found for descriptive statistics."

        return "DESCRIPTIVE STATISTICS\n" + "=" * 50 + "\n" + str(numeric_data.describe())

    def create_histograms(self, output_folder: str = "charts") -> None:
        """Create histograms for all numeric columns."""
        if self.data is None:
            raise ValueError("No data loaded. Run load_data() first.")

        output_path = Path(output_folder)
        output_path.mkdir(exist_ok=True)

        numeric_columns = self.data.select_dtypes(include="number").columns
        if len(numeric_columns) == 0:
            print("No numeric columns available for histograms.")
            return

        for column in numeric_columns:
            plt.figure(figsize=(8, 5))
            self.data[column].dropna().hist(bins=30)
            plt.title(f"Distribution of {column}")
            plt.xlabel(column)
            plt.ylabel("Frequency")
            plt.tight_layout()
            chart_path = output_path / f"{column}_histogram.png"
            plt.savefig(chart_path)
            plt.close()
            print(f"Saved chart: {chart_path}")

    def create_correlation_heatmap(self, output_folder: str = "charts") -> None:
        """Create a simple correlation heatmap for numeric columns."""
        if self.data is None:
            raise ValueError("No data loaded. Run load_data() first.")

        output_path = Path(output_folder)
        output_path.mkdir(exist_ok=True)

        numeric_data = self.data.select_dtypes(include="number")
        if numeric_data.shape[1] < 2:
            print("At least two numeric columns are required for a correlation heatmap.")
            return

        correlation = numeric_data.corr()

        plt.figure(figsize=(10, 7))
        plt.imshow(correlation, aspect="auto")
        plt.colorbar(label="Correlation")
        plt.xticks(range(len(correlation.columns)), correlation.columns, rotation=90)
        plt.yticks(range(len(correlation.columns)), correlation.columns)
        plt.title("Correlation Heatmap")
        plt.tight_layout()

        chart_path = output_path / "correlation_heatmap.png"
        plt.savefig(chart_path)
        plt.close()
        print(f"Saved chart: {chart_path}")

    def export_report(self, output_file: str = "analysis_report.txt") -> None:
        """Export a text report with key analysis results."""
        report_sections = [
            self.dataset_overview(),
            "\n\n" + self.missing_values_report(),
            "\n\n" + self.duplicate_report(),
            "\n\n" + self.descriptive_statistics(),
        ]

        Path(output_file).write_text("\n".join(report_sections), encoding="utf-8")
        print(f"Analysis report saved to: {output_file}")

    def run_full_analysis(self) -> None:
        """Run the full analysis workflow."""
        print("Loading data...")
        self.load_data()

        print("\n" + self.dataset_overview())
        print("\n" + self.missing_values_report())
        print("\n" + self.duplicate_report())
        print("\n" + self.descriptive_statistics())

        self.create_histograms()
        self.create_correlation_heatmap()
        self.export_report()


def main():
    parser = argparse.ArgumentParser(description="Data Analysis by Andy")
    parser.add_argument("file", help="Path to a CSV or Excel file")
    args = parser.parse_args()

    analyzer = DataAnalysisByAndy(args.file)
    analyzer.run_full_analysis()


if __name__ == "__main__":
    main()
