# 🚀 Universal Data Analysis Framework

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-stable-brightgreen.svg)
![Contributions](https://img.shields.io/badge/contributions-welcome-orange.svg)

**A comprehensive, automated framework for exploratory data analysis that works with any CSV dataset**

[Features](#-features) • [Installation](#-installation) • [Quick Start](#-quick-start) • [Documentation](#-documentation) • [Examples](#-examples)

</div>

---

## 📖 Overview

The Universal Data Analysis Framework is a powerful Python library designed to automate the entire exploratory data analysis (EDA) process. Whether you're a data scientist, analyst, or researcher, this framework provides comprehensive insights into any CSV dataset with just a few lines of code.

### ✨ Key Highlights

- **🤖 Fully Automated**: Complete EDA pipeline with zero manual configuration
- **📊 Universal Compatibility**: Works with any CSV dataset structure
- **🎨 Professional Visualizations**: Automatically generates publication-ready charts
- **🧠 AI-Powered Insights**: Intelligent recommendations and pattern detection
- **📤 Export Ready**: Multiple output formats (CSV, PNG, PDF, Markdown)
- **⚡ Performance Optimized**: Memory-efficient data processing and optimization

---

## 🎯 Features

### Core Analysis Capabilities

| Feature | Description | Output |
|---------|-------------|---------|
| **Data Overview** | Comprehensive dataset profiling and quality assessment | Summary statistics, data types, memory usage |
| **Smart Cleaning** | Automated handling of missing values, duplicates, and data types | Cleaned dataset with optimization log |
| **Statistical Analysis** | Advanced statistical measures and distribution analysis | Descriptive stats, normality tests, skewness |
| **Correlation Analysis** | Relationship detection between variables | Correlation matrix, strength classification |
| **Outlier Detection** | Multiple methods (IQR, Z-score, Modified Z-score) | Outlier identification and visualization |
| **Categorical Analysis** | Category distribution and diversity metrics | Value counts, entropy analysis |

### Visualization Suite

- **📈 Distribution Plots**: Histograms with KDE overlays
- **🔥 Correlation Heatmaps**: Interactive correlation matrices
- **📊 Box Plots**: Outlier detection and quartile analysis
- **🎯 Scatter Matrices**: Multi-variable relationship exploration
- **📋 Category Charts**: Top categories and frequency analysis

### Advanced Analytics

- **🎯 Feature Importance**: Correlation-based feature ranking
- **📈 Time Series Analysis**: Trend detection and seasonality
- **🔍 Segment Analysis**: Group-based statistical comparisons
- **💾 Memory Optimization**: Automatic data type optimization
- **🧠 AI Insights**: Intelligent pattern recognition and recommendations

---

## 🛠 Installation

### Requirements

- Python 3.8+
- pandas >= 1.5.0
- numpy >= 1.21.0
- matplotlib >= 3.5.0
- seaborn >= 0.11.0
- scipy >= 1.9.0

### Basic Installation

```bash
# Clone the repository
git clone https://github.com/Mohamed-Makki/Universal Data Analysis Framework.git
cd universal-data-analysis

# Install dependencies
pip install -r requirements.txt
```

### Development Installation

```bash
# Install with development dependencies
pip install -r requirements.txt

# Or install specific extras
pip install -e ".[dev,jupyter,ml,full]"
```

### Available Extras

- `full`: Complete feature set with advanced libraries
- `jupyter`: Jupyter notebook support
- `dev`: Development tools (testing, linting, formatting)
- `ml`: Machine learning extensions
- `all`: Everything included

---

## 🚀 Quick Start

### Simple Analysis

```python
from script import UniversalDataAnalyzer, run_complete_analysis

# Option 1: Complete automated analysis
analyzer, results = run_complete_analysis('your_data.csv')

# Option 2: Step-by-step analysis
analyzer = UniversalDataAnalyzer('your_data.csv')
analyzer.data_overview()
analyzer.clean_data()
analyzer.statistical_summary()
analyzer.create_comprehensive_visualizations()
insights = analyzer.generate_insights()
analyzer.export_results()
```

### Using Sample Data

```python
from script import load_sample_data, run_complete_analysis

# Generate sample dataset for testing
sample_df = load_sample_data()

# Run complete analysis
analyzer, results = run_complete_analysis(data=sample_df, filename="demo_analysis")
```

### Pandas DataFrame Input

```python
import pandas as pd
from script import UniversalDataAnalyzer

# Load your data
df = pd.read_csv('your_data.csv')

# Initialize analyzer with DataFrame
analyzer = UniversalDataAnalyzer(data=df)
analyzer.data_overview()
```

---

## 📊 Detailed Usage

### 1. Data Overview & Quality Assessment

```python
# Get comprehensive data overview
overview = analyzer.data_overview()

# Access specific metrics
print(f"Data completeness: {overview['basic_info']['rows']} rows")
print(f"Missing data: {overview['missing_data']}")
print(f"Data types: {overview['data_types']}")
```

### 2. Smart Data Cleaning

```python
# Automated cleaning with customization
cleaned_df = analyzer.clean_data(
    drop_duplicates=True,     # Remove duplicate rows
    handle_missing=True       # Handle missing values automatically
)

# Review cleaning steps
print("Cleaning log:", analyzer.cleaning_log)
```

### 3. Statistical Analysis

```python
# Comprehensive statistical summary
stats = analyzer.statistical_summary()

# Access specific analyses
correlations = stats['correlation_matrix']
strong_correlations = stats['strong_correlations']
advanced_stats = stats['advanced_stats']
```

### 4. Outlier Detection

```python
# Multiple outlier detection methods
outliers_iqr = analyzer.detect_outliers(method='iqr', threshold=1.5)
outliers_zscore = analyzer.detect_outliers(method='zscore', threshold=3)
outliers_modified = analyzer.detect_outliers(method='modified_zscore', threshold=3.5)

# Access outlier details
for column, results in outliers_iqr.items():
    print(f"{column}: {results['count']} outliers ({results['percentage']:.1f}%)")
```

### 5. Advanced Analytics

```python
from script import AdvancedAnalytics

# Initialize advanced analytics
advanced = AdvancedAnalytics(analyzer)

# Feature importance analysis
importance = advanced.feature_importance_analysis('target_column')

# Time series analysis
ts_results = advanced.time_series_analysis('date_column', 'value_column')

# Segment analysis
segments = advanced.segment_analysis('category_column', ['numeric_col1', 'numeric_col2'])
```

### 6. Visualization Control

```python
# Create and save visualizations
analyzer.create_comprehensive_visualizations(
    save_plots=True,
    output_dir="custom_plots"
)

# Individual plot creation (internal methods)
# Distribution plots, correlation heatmaps, box plots, etc.
```

### 7. Export and Reporting

```python
# Export comprehensive results
export_summary = analyzer.export_results(
    filename="my_analysis",
    include_plots=True,
    generate_report=True
)

# Files created:
# - results/data/my_analysis_cleaned.csv
# - results/data/my_analysis_statistical_summary.csv
# - results/data/my_analysis_correlation_matrix.csv
# - results/figures/distribution_analysis.png
# - results/figures/correlation_analysis.png
# - results/my_analysis_comprehensive_report.md
# - results/my_analysis_insights.txt
# - results/my_analysis_metadata.json
```

---

## 📈 Output Examples

### Console Output

```
🚀 Universal Data Analyzer Initialized
📊 Data loaded: 1,000 rows, 8 columns
💾 Memory usage: 0.06 MB
📅 Analysis started: 2024-01-15 10:30:45

============================================================
📋 DATA OVERVIEW & QUALITY ASSESSMENT
============================================================
📊 Dataset Shape: 1,000 rows × 8 columns
💾 Memory Usage: 0.06 MB
📂 Data Source: sample_data.csv

📈 Data Types Distribution:
   int64          → 3 columns
   float64        → 2 columns
   object         → 3 columns

⚠️  Missing Values Found (2 columns):
   income         →     50 ( 5.0%)
   satisfaction   →     30 ( 3.0%)

🔄 Duplicate Records: 0 (0.0%)
```

### Generated Insights

```
🧠 AI-POWERED INSIGHTS GENERATION
============================================================
 1. 📊 Dataset contains 1,000 records across 8 features
 2. ✅ Excellent data quality with 92.0% completeness
 3. 📈 'purchase_amount' shows highest variability (CV = 1.23)
 4. 🔗 Strong correlation found: 'income' ↔ 'spending_score' (r = 0.745)
 5. 🎯 'category' is moderately diverse (40.0% unique values)
 6. ✅ Low outlier rate (3.2%) indicates clean data

💡 RECOMMENDATIONS:
   • Focus on high-correlation variables for predictive modeling
   • Address data quality issues before advanced analysis
   • Consider outlier treatment for robust statistical inference
```

---

## 📁 Project Structure

```
Universal Data Analysis Framework/
├── 📄 script.py                 # Main framework code
├── 📄 requirements.txt          # Core dependencies
├── 📄 setup.py                  # Package setup configuration
├── 📄 README.md                 # This documentation
├── 📁 results/                  # Analysis outputs (auto-created)
│   ├── 📁 data/                # Cleaned datasets and summaries
│   ├── 📁 figures/             # Generated visualizations
│   ├── 📄 *_insights.txt       # AI-generated insights
│   ├── 📄 *_report.md          # Comprehensive reports
│   └── 📄 *_metadata.json     # Analysis metadata
├── 📁 tests/                   # Unit tests (optional)
├── 📁 examples/                # Usage examples (optional)
└── 📁 docs/                    # Additional documentation (optional)
```

---

## 🎨 Visualization Gallery

The framework automatically generates professional visualizations:

### Distribution Analysis
- **Histograms with KDE**: Show data distribution patterns
- **Normal Distribution Tests**: Statistical normality assessment
- **Skewness & Kurtosis**: Distribution shape analysis

### Correlation Analysis
- **Heatmaps**: Visual correlation matrices with color coding
- **Correlation Strength Distribution**: Meta-analysis of relationships
- **Scatter Plot Matrices**: Pairwise variable relationships

### Outlier Detection
- **Box Plots**: Quartile-based outlier identification
- **Statistical Bounds**: IQR and Z-score visualization
- **Outlier Summary Tables**: Detailed outlier statistics

### Categorical Analysis
- **Bar Charts**: Top categories and frequency distributions
- **Diversity Metrics**: Entropy and uniqueness analysis
- **Category Relationships**: Cross-tabulation analysis

---

## 🔧 Advanced Configuration

### Custom Analysis Pipeline

```python
# Custom analysis with specific parameters
analyzer = UniversalDataAnalyzer('data.csv')

# Custom cleaning
analyzer.clean_data(
    drop_duplicates=False,    # Keep duplicates
    handle_missing=True       # Handle missing values
)

# Custom outlier detection
outliers = analyzer.detect_outliers(
    method='modified_zscore',  # Use Modified Z-Score
    threshold=2.5             # More sensitive threshold
)

# Custom visualizations
analyzer.create_comprehensive_visualizations(
    save_plots=True,
    output_dir="custom_output"
)
```

### Memory Optimization

```python
# The framework automatically optimizes memory usage
# Monitor optimization results
print("Cleaning log:", analyzer.cleaning_log)
print("Memory savings:", analyzer._estimate_memory_savings())
```

### Batch Processing

```python
# Process multiple datasets
datasets = ['data1.csv', 'data2.csv', 'data3.csv']

for i, dataset in enumerate(datasets):
    analyzer, results = run_complete_analysis(
        data_path=dataset,
        filename=f"analysis_{i+1}"
    )
    print(f"Completed analysis for {dataset}")
```

---

## 🧪 Testing

### Run Sample Analysis

```python
# Test with built-in sample data
from script import load_sample_data, run_complete_analysis

sample_df = load_sample_data()
analyzer, results = run_complete_analysis(
    data=sample_df,
    filename="test_analysis"
)
print("Test completed successfully!")
```

### Validate Your Data

```python
# Quick data validation
analyzer = UniversalDataAnalyzer('your_data.csv')
overview = analyzer.data_overview()

# Check data quality
completeness = 100 - (overview['missing_data_percentage'] if 'missing_data_percentage' in overview else 0)
print(f"Data quality score: {completeness:.1f}%")
```

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### Development Setup

```bash
# Clone and setup development environment
git clone https://github.com/Mohamed-Makki/Universal Data Analysis Framework.git
cd universal-data-analysis

# Install development dependencies
pip install -r requirements.txt

# Install pre-commit hooks (if available)
pre-commit install
```

### Contribution Guidelines

1. **🐛 Bug Reports**: Use GitHub issues with detailed description
2. **💡 Feature Requests**: Describe the enhancement and use case
3. **🔧 Pull Requests**: Follow PEP 8, add tests, update documentation
4. **📖 Documentation**: Help improve examples and explanations

### Areas for Contribution

- 🔬 Additional statistical tests
- 📊 New visualization types
- 🤖 Enhanced AI insights
- 🌐 Export format extensions
- ⚡ Performance optimizations
- 🧪 Test coverage improvements

---

## 📞 Support & Contact

### Author Information
- **👨‍💻 Developer**: Mohamed Makki
- **📧 Email**: makki0749@gmail.com
- **🐙 GitHub**: [@Mohamed-Makki](https://github.com/Mohamed-Makki)

### Getting Help  

1. **📖 Documentation**: Check this README and code comments
2. **🐛 Issues**: Report bugs via GitHub Issues
3. **💬 Discussions**: Use GitHub Discussions for questions
4. **📧 Direct Contact**: Email for collaboration inquiries

### Community

- ⭐ Star the repository if you find it useful
- 🍴 Fork to create your own version
- 📢 Share with colleagues and friends
- 🐛 Report issues and suggest improvements

---

---

## 🙏 Acknowledgments

- **Pandas Team**: For the amazing data manipulation library
- **Matplotlib/Seaborn**: For powerful visualization capabilities
- **SciPy**: For comprehensive statistical functions
- **NumPy**: For efficient numerical computations
- **Open Source Community**: For inspiration and best practices

---

## 🗺 Roadmap

### Upcoming Features

- [ ] **🌐 Web Interface**: Browser-based analysis dashboard
- [ ] **🔌 Database Connectivity**: Direct SQL database integration
- [ ] **📱 Mobile Optimization**: Responsive visualization outputs
- [ ] **🤖 Machine Learning**: Automated model selection and training
- [ ] **📊 Interactive Plots**: Plotly-based interactive visualizations
- [ ] **🔄 Real-time Analysis**: Streaming data analysis capabilities
- [ ] **🌍 Multi-language Support**: Documentation and interface localization
- [ ] **☁️ Cloud Integration**: AWS/GCP/Azure deployment options

### Version History

- **v1.0.0** (Current): Core EDA framework with automated analysis
- **v0.9.0**: Beta version with basic functionality
- **v0.8.0**: Alpha version with proof of concept

---

<div align="center">

**🌟 Thank you for using the Universal Data Analysis Framework! 🌟**

*If this project helped you, please consider giving it a star ⭐*

[🔝 Back to Top](#-universal-data-analysis-framework)

</div>

