#!/usr/bin/env python3
"""
Setup script for Universal Data Analysis Framework
"""

from setuptools import setup, find_packages
import os

# Read README file
def read_readme():
    with open('README.md', 'r', encoding='utf-8') as fh:
        return fh.read()

# Read requirements
def read_requirements(filename='requirements.txt'):
    with open(filename, 'r') as f:
        return [line.strip() for line in f if line.strip() and not line.startswith('#')]

# Package metadata
PACKAGE_NAME = "universal-data-analyzer"
VERSION = "1.0.0"
AUTHOR = "Mohamed Makki"
AUTHOR_EMAIL = "makki0749@gmail.com"
DESCRIPTION = "A comprehensive, reusable framework for exploratory data analysis"
LONG_DESCRIPTION = read_readme()
URL = "https://github.com/Mohamed-Makki/Universal Data Analysis Framework"

# Requirements
INSTALL_REQUIRES = [
    'pandas>=1.5.0',
    'numpy>=1.21.0',
    'matplotlib>=3.5.0',
    'seaborn>=0.11.0',
    'scipy>=1.9.0'
]

EXTRAS_REQUIRE = {
    'full': [
        'openpyxl>=3.0.0',
        'xlrd>=2.0.0',
        'plotly>=5.0.0',
        'pandas-profiling>=3.0.0',
        'fpdf>=2.5.0',
        'numba>=0.56.0'
    ],
    'jupyter': [
        'jupyter>=1.0.0',
        'ipykernel>=6.0.0',
        'ipywidgets>=8.0.0'
    ],
    'dev': [
        'pytest>=7.0.0',
        'pytest-cov>=4.0.0',
        'black>=22.0.0',
        'flake8>=5.0.0',
        'isort>=5.10.0',
        'mypy>=0.991'
    ],
    'ml': [
        'scikit-learn>=1.1.0',
        'lightgbm>=3.3.0'
    ]
}

# All extras combined
EXTRAS_REQUIRE['all'] = list(set(
    sum(EXTRAS_REQUIRE.values(), [])
))

setup(
    name=PACKAGE_NAME,
    version=VERSION,
    author=AUTHOR,
    author_email=AUTHOR_EMAIL,
    description=DESCRIPTION,
    long_description=LONG_DESCRIPTION,
    long_description_content_type="text/markdown",
    url=URL,
    
    # Package configuration
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    
    # Requirements
    python_requires=">=3.8",
    install_requires=INSTALL_REQUIRES,
    extras_require=EXTRAS_REQUIRE,
    
    # Package data
    include_package_data=True,
    package_data={
        "": ["*.md", "*.txt", "*.yaml", "*.yml"],
    },
    
    # Entry points
    entry_points={
        "console_scripts": [
            "universal-analyzer=universal_data_analyzer:main",
        ],
    },
    
    # Classifiers
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Intended Audience :: Financial and Insurance Industry",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Information Analysis",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Office/Business :: Financial :: Spreadsheet",
    ],
    
    # Keywords
    keywords="data analysis, EDA, exploratory data analysis, statistics, visualization, pandas, data science",
    
    # Project URLs
    project_urls={
        "Bug Reports": f"{URL}/issues",
        "Source": URL,
        "Documentation": f"{URL}/wiki",
        "Funding": f"{URL}/sponsors",
    },
    
    # Additional metadata
    zip_safe=False,
    
    # Test configuration
    test_suite="tests",
    tests_require=[
        "pytest>=7.0.0",
        "pytest-cov>=4.0.0",
    ],
)