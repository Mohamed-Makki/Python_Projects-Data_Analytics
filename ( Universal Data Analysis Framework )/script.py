#!/usr/bin/env python3
"""
Universal Data Analysis Framework
A comprehensive, reusable framework for exploratory data analysis
Compatible with any CSV dataset for automated insights generation

Author: Mohamed Makki
Email: makki0749@gmail.com
GitHub: Mohamed-Makki
Version: 1.0.0
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from scipy.stats import shapiro, normaltest
import warnings
from typing import Optional, Dict, List, Tuple, Union
import os
from datetime import datetime
import json

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')

class UniversalDataAnalyzer:
    """
    A comprehensive data analysis framework that works with any CSV dataset.
    Provides automated EDA, statistical analysis, and insight generation.
    """
    
    def __init__(self, data_path: Optional[str] = None, data: Optional[pd.DataFrame] = None):
        """
        Initialize the Universal Data Analyzer
        
        Parameters:
        -----------
        data_path : str, optional
            Path to CSV file
        data : pd.DataFrame, optional
            Pandas DataFrame to analyze
        """
        if data_path:
            try:
                self.df = pd.read_csv(data_path)
                self.data_source = data_path
            except Exception as e:
                raise ValueError(f"Error loading data from {data_path}: {str(e)}")
                
        elif data is not None:
            self.df = data.copy()
            self.data_source = "DataFrame"
        else:
            raise ValueError("Either data_path or data must be provided")
        
        # Store original data info
        self.original_shape = self.df.shape
        self.original_dtypes = self.df.dtypes.copy()
        self.original_memory = self.df.memory_usage(deep=True).sum()
        
        # Analysis metadata
        self.analysis_timestamp = datetime.now()
        self.cleaning_log = []
        self.insights = []
        
        # Configure visualization style
        self._setup_plotting_style()
        
        print(f"🚀 Universal Data Analyzer Initialized")
        print(f"📊 Data loaded: {self.original_shape[0]:,} rows, {self.original_shape[1]} columns")
        print(f"💾 Memory usage: {self.original_memory / 1024**2:.2f} MB")
        print(f"📅 Analysis started: {self.analysis_timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
    
    def _setup_plotting_style(self):
        """Configure matplotlib and seaborn styling"""
        plt.style.use('default')
        sns.set_palette("husl")
        plt.rcParams['figure.figsize'] = (12, 8)
        plt.rcParams['font.size'] = 10
        plt.rcParams['axes.grid'] = True
        plt.rcParams['grid.alpha'] = 0.3
    
    def data_overview(self) -> Dict:
        """
        Comprehensive data overview and quality assessment
        
        Returns:
        --------
        dict: Complete data overview statistics
        """
        print("\n" + "="*60)
        print("📋 DATA OVERVIEW & QUALITY ASSESSMENT")
        print("="*60)
        
        overview = {}
        
        # Basic dataset information
        overview['basic_info'] = {
            'rows': len(self.df),
            'columns': len(self.df.columns),
            'memory_mb': self.df.memory_usage(deep=True).sum() / 1024**2,
            'data_source': self.data_source
        }
        
        print(f"📊 Dataset Shape: {self.df.shape[0]:,} rows × {self.df.shape[1]} columns")
        print(f"💾 Memory Usage: {overview['basic_info']['memory_mb']:.2f} MB")
        print(f"📂 Data Source: {self.data_source}")
        
        # Data types analysis
        dtype_counts = self.df.dtypes.value_counts()
        overview['data_types'] = dtype_counts.to_dict()
        
        print(f"\n📈 Data Types Distribution:")
        for dtype, count in dtype_counts.items():
            print(f"   {str(dtype):15} → {count:2d} columns")
        
        # Missing values analysis
        missing_data = self.df.isnull().sum()
        missing_percent = (missing_data / len(self.df)) * 100
        missing_summary = pd.DataFrame({
            'Missing_Count': missing_data,
            'Missing_Percentage': missing_percent
        }).round(2)
        
        columns_with_missing = missing_summary[missing_summary['Missing_Count'] > 0]
        overview['missing_data'] = columns_with_missing.to_dict('index')
        
        if len(columns_with_missing) > 0:
            print(f"\n⚠️  Missing Values Found ({len(columns_with_missing)} columns):")
            for col, stats in columns_with_missing.iterrows():
                print(f"   {col:20} → {stats['Missing_Count']:6.0f} ({stats['Missing_Percentage']:5.1f}%)")
        else:
            print("\n✅ No missing values found!")
        
        # Duplicate analysis
        duplicates = self.df.duplicated().sum()
        duplicate_percent = (duplicates / len(self.df)) * 100
        overview['duplicates'] = {
            'count': duplicates,
            'percentage': duplicate_percent
        }
        
        print(f"\n🔄 Duplicate Records: {duplicates:,} ({duplicate_percent:.1f}%)")
        
        # Column-wise statistics for numeric data
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        categorical_cols = self.df.select_dtypes(include=['object', 'category']).columns
        
        overview['column_types'] = {
            'numeric_columns': len(numeric_cols),
            'categorical_columns': len(categorical_cols),
            'datetime_columns': len(self.df.select_dtypes(include=['datetime']).columns)
        }
        
        print(f"\n📊 Column Types:")
        print(f"   Numeric:      {len(numeric_cols):2d} columns")
        print(f"   Categorical:  {len(categorical_cols):2d} columns")
        print(f"   DateTime:     {len(self.df.select_dtypes(include=['datetime']).columns):2d} columns")
        
        # Unique values analysis for categorical data
        if len(categorical_cols) > 0:
            print(f"\n🏷️  Categorical Data Diversity:")
            for col in categorical_cols[:5]:  # Show first 5 categorical columns
                unique_count = self.df[col].nunique()
                unique_percent = (unique_count / len(self.df)) * 100
                print(f"   {col:20} → {unique_count:4d} unique values ({unique_percent:5.1f}%)")
        
        # Memory optimization suggestions
        print(f"\n💡 Quick Insights:")
        print(f"   • Data completeness: {100 - (missing_data.sum() / (len(self.df) * len(self.df.columns)) * 100):.1f}%")
        print(f"   • Potential memory savings: {self._estimate_memory_savings():.1f} MB")
        
        return overview
    
    def _estimate_memory_savings(self) -> float:
        """Estimate potential memory savings from optimization"""
        savings = 0
        for col in self.df.select_dtypes(include=['int64']).columns:
            if self.df[col].min() >= 0:
                if self.df[col].max() < 255:
                    savings += (64 - 8) / 8 * len(self.df)
                elif self.df[col].max() < 65535:
                    savings += (64 - 16) / 8 * len(self.df)
        return savings / 1024**2
    
    def clean_data(self, drop_duplicates: bool = True, handle_missing: bool = True) -> pd.DataFrame:
        """
        Comprehensive data cleaning pipeline
        
        Parameters:
        -----------
        drop_duplicates : bool
            Whether to remove duplicate rows
        handle_missing : bool
            Whether to handle missing values automatically
        
        Returns:
        --------
        pd.DataFrame: Cleaned dataset
        """
        print("\n" + "="*60)
        print("🧹 DATA CLEANING PIPELINE")
        print("="*60)
        
        initial_rows = len(self.df)
        initial_memory = self.df.memory_usage(deep=True).sum()
        
        # 1. Remove duplicates
        if drop_duplicates:
            duplicates_before = self.df.duplicated().sum()
            self.df = self.df.drop_duplicates()
            duplicates_removed = duplicates_before
            
            if duplicates_removed > 0:
                print(f"🔄 Removed {duplicates_removed:,} duplicate records")
                self.cleaning_log.append(f"Removed {duplicates_removed} duplicates")
            else:
                print("✅ No duplicates found")
        
        # 2. Handle missing values
        if handle_missing:
            numeric_columns = self.df.select_dtypes(include=[np.number]).columns
            categorical_columns = self.df.select_dtypes(include=['object']).columns
            
            missing_handled = 0
            
            # Handle numeric missing values
            for col in numeric_columns:
                missing_count = self.df[col].isnull().sum()
                if missing_count > 0:
                    # Use median for numeric data (more robust to outliers)
                    median_val = self.df[col].median()
                    self.df[col].fillna(median_val, inplace=True)
                    missing_handled += missing_count
                    print(f"   📊 {col}: Filled {missing_count} missing values with median ({median_val:.2f})")
            
            # Handle categorical missing values
            for col in categorical_columns:
                missing_count = self.df[col].isnull().sum()
                if missing_count > 0:
                    mode_val = self.df[col].mode().iloc[0] if len(self.df[col].mode()) > 0 else 'Unknown'
                    self.df[col].fillna(mode_val, inplace=True)
                    missing_handled += missing_count
                    print(f"   🏷️  {col}: Filled {missing_count} missing values with mode ('{mode_val}')")
            
            if missing_handled > 0:
                self.cleaning_log.append(f"Handled {missing_handled} missing values")
                print(f"\n✅ Successfully handled {missing_handled:,} missing values")
            else:
                print("✅ No missing values to handle")
        
        # 3. Data type optimization
        optimized_cols = self._optimize_data_types()
        if optimized_cols > 0:
            print(f"⚡ Optimized {optimized_cols} column data types")
            self.cleaning_log.append(f"Optimized {optimized_cols} data types")
        
        # 4. Remove constant columns (if any)
        constant_cols = [col for col in self.df.columns if self.df[col].nunique() <= 1]
        if constant_cols:
            self.df = self.df.drop(columns=constant_cols)
            print(f"🗑️  Removed {len(constant_cols)} constant columns: {constant_cols}")
            self.cleaning_log.append(f"Removed {len(constant_cols)} constant columns")
        
        # Summary of cleaning
        final_rows = len(self.df)
        final_memory = self.df.memory_usage(deep=True).sum()
        
        rows_removed = initial_rows - final_rows
        memory_saved = (initial_memory - final_memory) / 1024**2
        
        print(f"\n📈 CLEANING SUMMARY:")
        print(f"   Rows processed: {initial_rows:,} → {final_rows:,} ({rows_removed:,} removed)")
        print(f"   Memory usage: {initial_memory/1024**2:.2f} MB → {final_memory/1024**2:.2f} MB ({memory_saved:+.2f} MB)")
        print(f"   Data quality improved: {len(self.cleaning_log)} optimization steps completed")
        
        return self.df
    
    def _optimize_data_types(self) -> int:
        """Optimize data types for memory efficiency"""
        optimized_count = 0
        
        # Optimize integer columns
        for col in self.df.select_dtypes(include=['int64']).columns:
            col_min, col_max = self.df[col].min(), self.df[col].max()
            
            if col_min >= 0:  # Unsigned integers
                if col_max < 255:
                    self.df[col] = self.df[col].astype('uint8')
                    optimized_count += 1
                elif col_max < 65535:
                    self.df[col] = self.df[col].astype('uint16')
                    optimized_count += 1
                elif col_max < 4294967295:
                    self.df[col] = self.df[col].astype('uint32')
                    optimized_count += 1
            else:  # Signed integers
                if col_min > -128 and col_max < 127:
                    self.df[col] = self.df[col].astype('int8')
                    optimized_count += 1
                elif col_min > -32768 and col_max < 32767:
                    self.df[col] = self.df[col].astype('int16')
                    optimized_count += 1
                elif col_min > -2147483648 and col_max < 2147483647:
                    self.df[col] = self.df[col].astype('int32')
                    optimized_count += 1
        
        # Optimize float columns
        for col in self.df.select_dtypes(include=['float64']).columns:
            if self.df[col].isnull().sum() == 0:  # No missing values
                self.df[col] = pd.to_numeric(self.df[col], downcast='float')
                optimized_count += 1
        
        return optimized_count
    
    def statistical_summary(self) -> Dict:
        """
        Comprehensive statistical analysis
        
        Returns:
        --------
        dict: Complete statistical summary
        """
        print("\n" + "="*60)
        print("📊 COMPREHENSIVE STATISTICAL ANALYSIS")
        print("="*60)
        
        stats_summary = {}
        
        # Basic descriptive statistics
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        
        if len(numeric_cols) > 0:
            desc_stats = self.df[numeric_cols].describe()
            stats_summary['descriptive_stats'] = desc_stats
            
            print("📈 Descriptive Statistics:")
            print(desc_stats.round(3))
            
            # Advanced statistics
            print(f"\n🔍 Advanced Statistical Measures:")
            
            advanced_stats = {}
            for col in numeric_cols:
                col_data = self.df[col].dropna()
                
                advanced_stats[col] = {
                    'skewness': stats.skew(col_data),
                    'kurtosis': stats.kurtosis(col_data),
                    'coefficient_of_variation': col_data.std() / col_data.mean() if col_data.mean() != 0 else np.nan
                }
                
                # Normality test
                if len(col_data) >= 3:
                    try:
                        _, p_value = normaltest(col_data)
                        advanced_stats[col]['normality_p_value'] = p_value
                        advanced_stats[col]['is_normal'] = p_value > 0.05
                    except:
                        advanced_stats[col]['normality_p_value'] = np.nan
                        advanced_stats[col]['is_normal'] = False
            
            stats_summary['advanced_stats'] = advanced_stats
            
            # Display advanced statistics
            for col, stats_dict in advanced_stats.items():
                print(f"\n   {col}:")
                print(f"      Skewness: {stats_dict['skewness']:8.3f} ({'Normal' if abs(stats_dict['skewness']) < 0.5 else 'Skewed'})")
                print(f"      Kurtosis: {stats_dict['kurtosis']:8.3f} ({'Normal' if abs(stats_dict['kurtosis']) < 0.5 else 'Heavy-tailed' if stats_dict['kurtosis'] > 0 else 'Light-tailed'})")
                print(f"      Coef. Var: {stats_dict['coefficient_of_variation']:7.3f}")
                if not np.isnan(stats_dict['normality_p_value']):
                    print(f"      Normality: {'Yes' if stats_dict['is_normal'] else 'No':>8} (p={stats_dict['normality_p_value']:.3f})")
        
        # Correlation analysis
        if len(numeric_cols) > 1:
            print(f"\n🔗 CORRELATION ANALYSIS:")
            
            correlation_matrix = self.df[numeric_cols].corr()
            stats_summary['correlation_matrix'] = correlation_matrix
            
            # Find strong correlations
            high_correlations = []
            for i in range(len(correlation_matrix.columns)):
                for j in range(i+1, len(correlation_matrix.columns)):
                    corr_val = correlation_matrix.iloc[i, j]
                    if abs(corr_val) > 0.5:  # Strong correlation threshold
                        high_correlations.append({
                            'var1': correlation_matrix.columns[i],
                            'var2': correlation_matrix.columns[j],
                            'correlation': corr_val,
                            'strength': self._correlation_strength(abs(corr_val))
                        })
            
            # Sort by absolute correlation value
            high_correlations.sort(key=lambda x: abs(x['correlation']), reverse=True)
            stats_summary['strong_correlations'] = high_correlations
            
            if high_correlations:
                print(f"   Found {len(high_correlations)} strong correlations (|r| > 0.5):")
                for item in high_correlations[:5]:  # Show top 5
                    print(f"   {item['var1']:20} ↔ {item['var2']:20} r={item['correlation']:+.3f} ({item['strength']})")
            else:
                print("   No strong correlations found (|r| > 0.5)")
        
        # Categorical data analysis
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        if len(categorical_cols) > 0:
            print(f"\n🏷️  CATEGORICAL DATA ANALYSIS:")
            
            categorical_stats = {}
            for col in categorical_cols:
                value_counts = self.df[col].value_counts()
                
                categorical_stats[col] = {
                    'unique_values': self.df[col].nunique(),
                    'most_frequent': value_counts.index[0],
                    'most_frequent_count': value_counts.iloc[0],
                    'most_frequent_percentage': (value_counts.iloc[0] / len(self.df)) * 100,
                    'entropy': stats.entropy(value_counts.values)  # Measure of diversity
                }
                
                print(f"   {col:20} → {categorical_stats[col]['unique_values']:4d} categories, "
                      f"top: '{categorical_stats[col]['most_frequent']}' "
                      f"({categorical_stats[col]['most_frequent_percentage']:.1f}%)")
            
            stats_summary['categorical_stats'] = categorical_stats
        
        return stats_summary
    
    def _correlation_strength(self, corr_value: float) -> str:
        """Classify correlation strength"""
        if corr_value >= 0.9:
            return "Very Strong"
        elif corr_value >= 0.7:
            return "Strong"
        elif corr_value >= 0.5:
            return "Moderate"
        elif corr_value >= 0.3:
            return "Weak"
        else:
            return "Very Weak"
    
    def detect_outliers(self, method: str = 'iqr', threshold: float = 1.5) -> Dict:
        """
        Advanced outlier detection with multiple methods
        
        Parameters:
        -----------
        method : str
            'iqr', 'zscore', or 'modified_zscore'
        threshold : float
            Threshold for outlier detection
        
        Returns:
        --------
        dict: Outlier analysis results
        """
        print("\n" + "="*60)
        print("🎯 ADVANCED OUTLIER DETECTION")
        print("="*60)
        
        numeric_columns = self.df.select_dtypes(include=[np.number]).columns
        outlier_results = {}
        
        if len(numeric_columns) == 0:
            print("❌ No numeric columns found for outlier detection")
            return outlier_results
        
        print(f"🔍 Using {method.upper()} method with threshold: {threshold}")
        
        total_outliers = 0
        
        for col in numeric_columns:
            col_data = self.df[col].dropna()
            
            if method == 'iqr':
                Q1 = col_data.quantile(0.25)
                Q3 = col_data.quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - threshold * IQR
                upper_bound = Q3 + threshold * IQR
                
                outliers_mask = (self.df[col] < lower_bound) | (self.df[col] > upper_bound)
                
            elif method == 'zscore':
                z_scores = np.abs(stats.zscore(col_data))
                outliers_mask = z_scores > threshold
                lower_bound, upper_bound = None, None
                
            elif method == 'modified_zscore':
                median = col_data.median()
                mad = stats.median_abs_deviation(col_data)
                modified_z_scores = 0.6745 * (col_data - median) / mad
                outliers_mask = np.abs(modified_z_scores) > threshold
                lower_bound, upper_bound = None, None
            
            outliers_count = outliers_mask.sum()
            outliers_percentage = (outliers_count / len(self.df)) * 100
            
            outlier_results[col] = {
                'count': outliers_count,
                'percentage': outliers_percentage,
                'indices': self.df[outliers_mask].index.tolist(),
                'method': method,
                'threshold': threshold,
                'bounds': {'lower': lower_bound, 'upper': upper_bound}
            }
            
            total_outliers += outliers_count
            
            if outliers_count > 0:
                bounds_info = ""
                if lower_bound is not None:
                    bounds_info = f" (bounds: {lower_bound:.2f} to {upper_bound:.2f})"
                
                print(f"   {col:20} → {outliers_count:4d} outliers ({outliers_percentage:5.1f}%){bounds_info}")
            else:
                print(f"   {col:20} → {'No outliers':>15}")
        
        print(f"\n📊 OUTLIER SUMMARY:")
        print(f"   Total outliers detected: {total_outliers:,}")
        print(f"   Overall outlier rate: {(total_outliers / (len(self.df) * len(numeric_columns))) * 100:.2f}%")
        
        # Identify columns with highest outlier rates
        high_outlier_cols = [(col, data['percentage']) for col, data in outlier_results.items() 
                            if data['percentage'] > 5]  # More than 5% outliers
        
        if high_outlier_cols:
            high_outlier_cols.sort(key=lambda x: x[1], reverse=True)
            print(f"\n⚠️  Columns with high outlier rates (>5%):")
            for col, percentage in high_outlier_cols:
                print(f"   {col}: {percentage:.1f}%")
        
        return outlier_results
    
    def create_comprehensive_visualizations(self, save_plots: bool = True, output_dir: str = "results/figures") -> None:
        """
        Create comprehensive visualization suite
        
        Parameters:
        -----------
        save_plots : bool
            Whether to save plots to files
        output_dir : str
            Directory to save plots
        """
        print("\n" + "="*60)
        print("🎨 COMPREHENSIVE VISUALIZATION SUITE")
        print("="*60)
        
        if save_plots:
            os.makedirs(output_dir, exist_ok=True)
            print(f"📁 Saving plots to: {output_dir}")
        
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        
        # 1. Distribution Analysis
        if len(numeric_cols) > 0:
            self._create_distribution_plots(numeric_cols, save_plots, output_dir)
        
        # 2. Correlation Analysis
        if len(numeric_cols) > 1:
            self._create_correlation_plots(numeric_cols, save_plots, output_dir)
        
        # 3. Categorical Analysis
        if len(categorical_cols) > 0:
            self._create_categorical_plots(categorical_cols, save_plots, output_dir)
        
        # 4. Outlier Visualization
        if len(numeric_cols) > 0:
            self._create_outlier_plots(numeric_cols, save_plots, output_dir)
        
        # 5. Relationship Analysis
        if len(numeric_cols) >= 2 and len(categorical_cols) > 0:
            self._create_relationship_plots(numeric_cols, categorical_cols, save_plots, output_dir)
        
        print("✅ Visualization suite completed!")
    
    def _create_distribution_plots(self, numeric_cols: List[str], save_plots: bool, output_dir: str) -> None:
        """Create distribution analysis plots"""
        print("📊 Creating distribution plots...")
        
        n_cols = min(4, len(numeric_cols))
        n_rows = (len(numeric_cols) + 3) // 4
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(20, 5*n_rows))
        if n_rows == 1:
            axes = axes.reshape(1, -1) if n_cols > 1 else [axes]
        axes = axes.flatten() if len(numeric_cols) > 1 else [axes]
        
        for i, col in enumerate(numeric_cols):
            if i < len(axes):
                # Histogram with KDE
                axes[i].hist(self.df[col].dropna(), bins=30, alpha=0.7, density=True, 
                           color='skyblue', edgecolor='black')
                
                # Add KDE curve
                try:
                    data = self.df[col].dropna()
                    if len(data) > 1:
                        kde = stats.gaussian_kde(data)
                        x_range = np.linspace(data.min(), data.max(), 100)
                        axes[i].plot(x_range, kde(x_range), 'r-', linewidth=2, label='KDE')
                except:
                    pass
                
                axes[i].set_title(f'Distribution: {col}')
                axes[i].set_xlabel(col)
                axes[i].set_ylabel('Density')
                axes[i].legend()
                axes[i].grid(True, alpha=0.3)
        
        # Hide empty subplots
        for i in range(len(numeric_cols), len(axes)):
            axes[i].set_visible(False)
        
        plt.tight_layout()
        if save_plots:
            plt.savefig(f"{output_dir}/distribution_analysis.png", dpi=300, bbox_inches='tight')
        plt.show()
    
    def _create_correlation_plots(self, numeric_cols: List[str], save_plots: bool, output_dir: str) -> None:
        """Create correlation analysis plots"""
        print("🔗 Creating correlation plots...")
        
        correlation_matrix = self.df[numeric_cols].corr()
        
        # Create correlation heatmap
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 8))
        
        # Heatmap
        sns.heatmap(correlation_matrix, annot=True, cmap='RdYlBu_r', center=0,
                   square=True, fmt='.2f', ax=ax1)
        ax1.set_title('Correlation Matrix Heatmap')
        
        # Correlation strength distribution
        correlations = []
        for i in range(len(correlation_matrix.columns)):
            for j in range(i+1, len(correlation_matrix.columns)):
                correlations.append(abs(correlation_matrix.iloc[i, j]))
        
        ax2.hist(correlations, bins=20, alpha=0.7, color='lightgreen', edgecolor='black')
        ax2.set_title('Distribution of Correlation Strengths')
        ax2.set_xlabel('Absolute Correlation')
        ax2.set_ylabel('Frequency')
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        if save_plots:
            plt.savefig(f"{output_dir}/correlation_analysis.png", dpi=300, bbox_inches='tight')
        plt.show()
    
    def _create_categorical_plots(self, categorical_cols: List[str], save_plots: bool, output_dir: str) -> None:
        """Create categorical analysis plots"""
        print("🏷️  Creating categorical plots...")
        
        n_cols = min(2, len(categorical_cols))
        n_rows = (len(categorical_cols) + 1) // 2
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(16, 6*n_rows))
        if n_rows == 1:
            axes = axes.reshape(1, -1) if n_cols > 1 else [axes]
        axes = axes.flatten() if len(categorical_cols) > 1 else [axes]
        
        for i, col in enumerate(categorical_cols[:len(axes)]):
            # Get top categories
            value_counts = self.df[col].value_counts().head(10)
            
            # Create bar plot
            bars = axes[i].bar(range(len(value_counts)), value_counts.values, 
                              color=plt.cm.Set3(np.linspace(0, 1, len(value_counts))))
            
            axes[i].set_title(f'Top 10 Categories: {col}')
            axes[i].set_xlabel(col)
            axes[i].set_ylabel('Count')
            axes[i].set_xticks(range(len(value_counts)))
            axes[i].set_xticklabels(value_counts.index, rotation=45, ha='right')
            
            # Add value labels on bars
            for bar, value in zip(bars, value_counts.values):
                axes[i].text(bar.get_x() + bar.get_width()/2, bar.get_height() + value*0.01,
                           f'{value}', ha='center', va='bottom')
            
            axes[i].grid(True, alpha=0.3)
        
        # Hide empty subplots
        for i in range(len(categorical_cols), len(axes)):
            axes[i].set_visible(False)
        
        plt.tight_layout()
        if save_plots:
            plt.savefig(f"{output_dir}/categorical_analysis.png", dpi=300, bbox_inches='tight')
        plt.show()
    
    def _create_outlier_plots(self, numeric_cols: List[str], save_plots: bool, output_dir: str) -> None:
        """Create outlier visualization plots"""
        print("🎯 Creating outlier detection plots...")
        
        n_cols = min(4, len(numeric_cols))
        n_rows = (len(numeric_cols) + 3) // 4
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(20, 5*n_rows))
        if n_rows == 1:
            axes = axes.reshape(1, -1) if n_cols > 1 else [axes]
        axes = axes.flatten() if len(numeric_cols) > 1 else [axes]
        
        for i, col in enumerate(numeric_cols[:len(axes)]):
            # Box plot for outlier detection
            box_plot = axes[i].boxplot(self.df[col].dropna(), patch_artist=True)
            box_plot['boxes'][0].set_facecolor('lightblue')
            box_plot['boxes'][0].set_alpha(0.7)
            
            axes[i].set_title(f'Box Plot: {col}')
            axes[i].set_ylabel(col)
            axes[i].grid(True, alpha=0.3)
            
            # Add statistics text
            stats_text = f"Median: {self.df[col].median():.2f}\n"
            stats_text += f"IQR: {self.df[col].quantile(0.75) - self.df[col].quantile(0.25):.2f}"
            axes[i].text(0.02, 0.98, stats_text, transform=axes[i].transAxes,
                        verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
        
        # Hide empty subplots
        for i in range(len(numeric_cols), len(axes)):
            axes[i].set_visible(False)
        
        plt.tight_layout()
        if save_plots:
            plt.savefig(f"{output_dir}/outlier_analysis.png", dpi=300, bbox_inches='tight')
        plt.show()
    
    def _create_relationship_plots(self, numeric_cols: List[str], categorical_cols: List[str], 
                                 save_plots: bool, output_dir: str) -> None:
        """Create relationship analysis plots"""
        print("🔄 Creating relationship plots...")
        
        if len(numeric_cols) >= 2:
            # Scatter plot matrix for top numeric columns
            top_numeric = numeric_cols[:4]  # Limit to 4 for readability
            
            fig, axes = plt.subplots(len(top_numeric), len(top_numeric), 
                                   figsize=(16, 16))
            
            if len(top_numeric) == 1:
                axes = [[axes]]
            elif len(top_numeric) == 2:
                axes = axes.reshape(2, 2)
            
            for i, col1 in enumerate(top_numeric):
                for j, col2 in enumerate(top_numeric):
                    ax = axes[i][j]
                    
                    if i == j:
                        # Diagonal: histogram
                        ax.hist(self.df[col1].dropna(), bins=20, alpha=0.7, 
                               color='skyblue', edgecolor='black')
                        ax.set_title(f'{col1}')
                    else:
                        # Off-diagonal: scatter plot
                        ax.scatter(self.df[col2], self.df[col1], alpha=0.6, s=20)
                        ax.set_xlabel(col2)
                        ax.set_ylabel(col1)
                        
                        # Add correlation coefficient
                        corr = self.df[[col1, col2]].corr().iloc[0, 1]
                        ax.text(0.05, 0.95, f'r = {corr:.3f}', 
                               transform=ax.transAxes, verticalalignment='top',
                               bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
                    
                    ax.grid(True, alpha=0.3)
            
            plt.tight_layout()
            if save_plots:
                plt.savefig(f"{output_dir}/relationship_analysis.png", dpi=300, bbox_inches='tight')
            plt.show()
    
    def generate_insights(self) -> List[str]:
        """
        Generate intelligent insights from the analysis
        
        Returns:
        --------
        list: Generated insights and recommendations
        """
        print("\n" + "="*60)
        print("🧠 AI-POWERED INSIGHTS GENERATION")
        print("="*60)
        
        insights = []
        
        # Dataset overview insights
        insights.append(f"📊 Dataset contains {len(self.df):,} records across {len(self.df.columns)} features")
        
        # Data quality insights
        missing_percentage = (self.df.isnull().sum().sum() / (len(self.df) * len(self.df.columns))) * 100
        if missing_percentage < 5:
            insights.append(f"✅ Excellent data quality with {100-missing_percentage:.1f}% completeness")
        elif missing_percentage < 15:
            insights.append(f"⚠️ Good data quality but {missing_percentage:.1f}% missing values need attention")
        else:
            insights.append(f"❌ Data quality concerns: {missing_percentage:.1f}% missing values require investigation")
        
        # Numerical data insights
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            # Variability insight
            cv_data = []
            for col in numeric_cols:
                mean_val = self.df[col].mean()
                if mean_val != 0:
                    cv = self.df[col].std() / mean_val
                    cv_data.append((col, cv))
            
            if cv_data:
                cv_data.sort(key=lambda x: x[1], reverse=True)
                highest_var_col = cv_data[0][0]
                insights.append(f"📈 '{highest_var_col}' shows highest variability (CV = {cv_data[0][1]:.2f})")
            
            # Correlation insights
            if len(numeric_cols) > 1:
                corr_matrix = self.df[numeric_cols].corr()
                high_corrs = []
                
                for i in range(len(corr_matrix.columns)):
                    for j in range(i+1, len(corr_matrix.columns)):
                        corr_val = abs(corr_matrix.iloc[i, j])
                        if corr_val > 0.7:
                            high_corrs.append((corr_matrix.columns[i], 
                                            corr_matrix.columns[j], corr_val))
                
                if high_corrs:
                    high_corrs.sort(key=lambda x: x[2], reverse=True)
                    var1, var2, corr_val = high_corrs[0]
                    insights.append(f"🔗 Strong correlation found: '{var1}' ↔ '{var2}' (r = {corr_val:.3f})")
                else:
                    insights.append("🔗 No strong correlations detected - variables appear independent")
        
        # Categorical data insights
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        if len(categorical_cols) > 0:
            diversity_scores = []
            for col in categorical_cols:
                unique_ratio = self.df[col].nunique() / len(self.df)
                diversity_scores.append((col, unique_ratio))
            
            diversity_scores.sort(key=lambda x: x[1], reverse=True)
            most_diverse_col, diversity = diversity_scores[0]
            
            if diversity > 0.8:
                insights.append(f"🎯 '{most_diverse_col}' is highly diverse ({diversity:.1%} unique values)")
            elif diversity < 0.1:
                insights.append(f"🏷️ '{most_diverse_col}' shows low diversity - consider grouping categories")
        
        # Outlier insights
        outlier_results = self.detect_outliers(method='iqr')
        if outlier_results:
            total_outliers = sum(result['count'] for result in outlier_results.values())
            outlier_rate = (total_outliers / (len(self.df) * len(numeric_cols))) * 100
            
            if outlier_rate > 10:
                insights.append(f"⚠️ High outlier rate detected ({outlier_rate:.1f}%) - investigate data collection")
            elif outlier_rate > 5:
                insights.append(f"🎯 Moderate outlier presence ({outlier_rate:.1f}%) - consider robust methods")
            else:
                insights.append(f"✅ Low outlier rate ({outlier_rate:.1f}%) indicates clean data")
        
        # Memory optimization insight
        memory_mb = self.df.memory_usage(deep=True).sum() / 1024**2
        if memory_mb > 100:
            insights.append(f"💾 Large dataset ({memory_mb:.1f} MB) - consider data type optimization")
        
        # Business recommendations
        insights.append("💡 RECOMMENDATIONS:")
        if len(insights) > 5:
            insights.append("   • Focus on high-correlation variables for predictive modeling")
            insights.append("   • Address data quality issues before advanced analysis")
            insights.append("   • Consider outlier treatment for robust statistical inference")
        
        # Print insights
        for i, insight in enumerate(insights, 1):
            if insight.startswith("💡"):
                print(f"\n{insight}")
            elif insight.startswith("   •"):
                print(f"{insight}")
            else:
                print(f"{i-1:2d}. {insight}")
        
        self.insights = insights
        return insights
    
    def export_results(self, filename: str = "analysis_results", 
                      include_plots: bool = True, generate_report: bool = True) -> Dict:
        """
        Export comprehensive analysis results
        
        Parameters:
        -----------
        filename : str
            Base filename for exports
        include_plots : bool
            Whether to generate and save plots
        generate_report : bool
            Whether to generate a summary report
        
        Returns:
        --------
        dict: Export summary
        """
        print("\n" + "="*60)
        print("📤 EXPORTING ANALYSIS RESULTS")
        print("="*60)
        
        # Get project root (directory where script.py is located)
        project_root = os.path.dirname(os.path.abspath(__file__))

        # Create results directory inside project
        results_dir = os.path.join(project_root, "results")
        os.makedirs(results_dir, exist_ok=True)
        os.makedirs(os.path.join(results_dir, "data"), exist_ok=True)

        if include_plots:
            os.makedirs(os.path.join(results_dir, "figures"), exist_ok=True)

        export_summary = {
            'export_timestamp': datetime.now().isoformat(),
            'original_shape': self.original_shape,
            'final_shape': self.df.shape,
            'files_created': []
        }

        # 1. Export cleaned dataset
        cleaned_file = f"{results_dir}/data/{filename}_cleaned.csv"
        self.df.to_csv(cleaned_file, index=False)
        export_summary['files_created'].append(cleaned_file)
        print(f"💾 Cleaned dataset: {cleaned_file}")
        
        # 2. Export statistical summary
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            summary_stats = self.df[numeric_cols].describe()
            summary_file = f"{results_dir}/data/{filename}_statistical_summary.csv"
            summary_stats.to_csv(summary_file)
            export_summary['files_created'].append(summary_file)
            print(f"📊 Statistical summary: {summary_file}")
        
        # 3. Export correlation matrix
        if len(numeric_cols) > 1:
            corr_matrix = self.df[numeric_cols].corr()
            corr_file = f"{results_dir}/data/{filename}_correlation_matrix.csv"
            corr_matrix.to_csv(corr_file)
            export_summary['files_created'].append(corr_file)
            print(f"🔗 Correlation matrix: {corr_file}")
        
        # 4. Export insights
        if self.insights:
            insights_file = f"{results_dir}/{filename}_insights.txt"
            with open(insights_file, 'w', encoding="utf-8") as f:
                f.write(f"Analysis Insights - {self.analysis_timestamp.strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 60 + "\n\n")
                for insight in self.insights:
                    f.write(f"{insight}\n")
            
            export_summary['files_created'].append(insights_file)
            print(f"🧠 Insights report: {insights_file}")
        
        # 5. Generate comprehensive plots
        if include_plots:
            try:
                self.create_comprehensive_visualizations(
                    save_plots=True, 
                    output_dir=f"{results_dir}/figures"
                )
                plot_files = [
                    "distribution_analysis.png",
                    "correlation_analysis.png", 
                    "categorical_analysis.png",
                    "outlier_analysis.png",
                    "relationship_analysis.png"
                ]
                
                for plot_file in plot_files:
                    full_path = f"{results_dir}/figures/{plot_file}"
                    if os.path.exists(full_path):
                        export_summary['files_created'].append(full_path)
                
                print(f"🎨 Visualizations saved to: {results_dir}/figures/")
                
            except Exception as e:
                print(f"⚠️ Warning: Could not generate all plots - {str(e)}")
        
        # 6. Generate comprehensive report
        if generate_report:
            report_file = f"{results_dir}/{filename}_comprehensive_report.md"
            self._generate_markdown_report(report_file)
            export_summary['files_created'].append(report_file)
            print(f"📋 Comprehensive report: {report_file}")
        
        # 7. Export metadata
        metadata = {
            'analysis_info': {
                'timestamp': self.analysis_timestamp.isoformat(),
                'data_source': self.data_source,
                'original_shape': self.original_shape,
                'final_shape': self.df.shape,
                'processing_steps': self.cleaning_log
            },
            'export_summary': export_summary
        }
        
        metadata_file = f"{results_dir}/{filename}_metadata.json"
        with open(metadata_file, 'w', encoding="utf-8") as f:
            json.dump(metadata, f, indent=2)
        export_summary['files_created'].append(metadata_file)
        
        print(f"\n✅ EXPORT COMPLETED!")
        print(f"📁 Total files created: {len(export_summary['files_created'])}")
        print(f"📊 Results saved to: {results_dir}/")
        
        return export_summary
    
    def _generate_markdown_report(self, report_file: str) -> None:
        """Generate comprehensive markdown report"""
        
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        
        with open(report_file, 'w', encoding="utf-8") as f:
            f.write(f"# Data Analysis Report\n\n")
            f.write(f"**Generated:** {self.analysis_timestamp.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"**Data Source:** {self.data_source}\n")
            f.write(f"**Author:** Mohamed Makki\n")
            f.write(f"**Email:** makki0749@gmail.com\n\n")
            
            # Executive Summary
            f.write("## Executive Summary\n\n")
            f.write(f"- **Dataset Size:** {len(self.df):,} records × {len(self.df.columns)} features\n")
            f.write(f"- **Data Quality:** {100 - (self.df.isnull().sum().sum() / (len(self.df) * len(self.df.columns)) * 100):.1f}% complete\n")
            f.write(f"- **Numeric Features:** {len(numeric_cols)}\n")
            f.write(f"- **Categorical Features:** {len(categorical_cols)}\n\n")
            
            # Data Quality Assessment
            f.write("## Data Quality Assessment\n\n")
            missing_data = self.df.isnull().sum()
            if missing_data.sum() > 0:
                f.write("### Missing Values\n\n")
                f.write("| Column | Missing Count | Percentage |\n")
                f.write("|--------|---------------|------------|\n")
                for col, count in missing_data[missing_data > 0].items():
                    percentage = (count / len(self.df)) * 100
                    f.write(f"| {col} | {count:,} | {percentage:.1f}% |\n")
                f.write("\n")
            else:
                f.write("✅ **No missing values detected**\n\n")
            
            # Statistical Summary
            if len(numeric_cols) > 0:
                f.write("## Statistical Summary\n\n")
                f.write("### Descriptive Statistics\n\n")
                desc_stats = self.df[numeric_cols].describe()
                f.write(desc_stats.to_markdown())
                f.write("\n\n")
            
            # Key Insights
            if self.insights:
                f.write("## Key Insights\n\n")
                for insight in self.insights:
                    if not insight.startswith("💡") and not insight.startswith("   •"):
                        f.write(f"- {insight}\n")
                f.write("\n")
            
            # Processing Log
            if self.cleaning_log:
                f.write("## Data Processing Steps\n\n")
                for i, step in enumerate(self.cleaning_log, 1):
                    f.write(f"{i}. {step}\n")
                f.write("\n")
            
            f.write("---\n")
            f.write("*Report generated by Universal Data Analysis Framework*\n")
            f.write("*Developed by Mohamed Makki - makki0749@gmail.com*\n")


def run_complete_analysis(data_path: Optional[str] = None, 
                         data: Optional[pd.DataFrame] = None,
                         export_results: bool = True,
                         filename: str = "complete_analysis") -> Tuple[UniversalDataAnalyzer, Dict]:
    """
    Run complete automated analysis pipeline
    
    Parameters:
    -----------
    data_path : str, optional
        Path to CSV file
    data : pd.DataFrame, optional
        Pandas DataFrame to analyze
    export_results : bool
        Whether to export results automatically
    filename : str
        Base filename for exports
    
    Returns:
    --------
    tuple: (analyzer_instance, results_summary)
    """
    
    print("🚀 STARTING COMPLETE ANALYSIS PIPELINE")
    print("="*60)
    
    # Initialize analyzer
    analyzer = UniversalDataAnalyzer(data_path=data_path, data=data)
    
    # Run analysis pipeline
    try:
        # Step 1: Data Overview
        overview_results = analyzer.data_overview()
        
        # Step 2: Data Cleaning
        analyzer.clean_data()
        
        # Step 3: Statistical Analysis
        stats_results = analyzer.statistical_summary()
        
        # Step 4: Outlier Detection
        outlier_results = analyzer.detect_outliers()
        
        # Step 5: Visualization
        analyzer.create_comprehensive_visualizations(save_plots=export_results)
        
        # Step 6: Insight Generation
        insights = analyzer.generate_insights()
        
        # Step 7: Export Results
        export_summary = {}
        if export_results:
            export_summary = analyzer.export_results(
                filename=filename,
                include_plots=True,
                generate_report=True
            )
        
        # Compile results summary
        results_summary = {
            'analysis_timestamp': analyzer.analysis_timestamp.isoformat(),
            'original_shape': analyzer.original_shape,
            'final_shape': analyzer.df.shape,
            'data_quality_score': 100 - (analyzer.df.isnull().sum().sum() / (len(analyzer.df) * len(analyzer.df.columns)) * 100),
            'processing_steps': len(analyzer.cleaning_log),
            'insights_generated': len(insights),
            'export_summary': export_summary
        }
        
        print("\n" + "="*60)
        print("🎉 ANALYSIS PIPELINE COMPLETED SUCCESSFULLY!")
        print("="*60)
        print(f"✅ Data processed: {analyzer.original_shape[0]:,} → {analyzer.df.shape[0]:,} records")
        print(f"✅ Data quality: {results_summary['data_quality_score']:.1f}%")
        print(f"✅ Processing steps: {results_summary['processing_steps']}")
        print(f"✅ Insights generated: {results_summary['insights_generated']}")
        
        if export_results:
            print(f"✅ Files exported: {len(export_summary.get('files_created', []))}")
            print(f"📁 Results location: results/")
        
        return analyzer, results_summary
        
    except Exception as e:
        print(f"❌ ERROR in analysis pipeline: {str(e)}")
        print("Please check your data and try again.")
        raise


class AdvancedAnalytics:
    """
    Advanced analytics extensions for the Universal Data Analyzer
    """
    
    def __init__(self, analyzer: UniversalDataAnalyzer):
        self.analyzer = analyzer
        self.df = analyzer.df
    
    def feature_importance_analysis(self, target_column: str) -> Dict:
        """
        Analyze feature importance for a target variable
        
        Parameters:
        -----------
        target_column : str
            Name of the target column
        
        Returns:
        --------
        dict: Feature importance results
        """
        if target_column not in self.df.columns:
            raise ValueError(f"Target column '{target_column}' not found in dataset")
        
        print(f"\n🎯 FEATURE IMPORTANCE ANALYSIS")
        print(f"Target Variable: {target_column}")
        print("="*50)
        
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns.tolist()
        if target_column in numeric_cols:
            numeric_cols.remove(target_column)
        
        importance_results = {}
        
        # Correlation-based importance for numeric target
        if self.df[target_column].dtype in ['int64', 'float64']:
            correlations = []
            for col in numeric_cols:
                try:
                    corr = self.df[col].corr(self.df[target_column])
                    if not np.isnan(corr):
                        correlations.append((col, abs(corr)))
                except:
                    continue
            
            correlations.sort(key=lambda x: x[1], reverse=True)
            importance_results['correlation_importance'] = correlations
            
            print("Top 10 Features by Correlation:")
            for i, (feature, importance) in enumerate(correlations[:10], 1):
                print(f"{i:2d}. {feature:25} → {importance:.3f}")
        
        return importance_results
    
    def time_series_analysis(self, date_column: str, value_column: str) -> Dict:
        """
        Basic time series analysis
        
        Parameters:
        -----------
        date_column : str
            Name of the date/datetime column
        value_column : str
            Name of the value column to analyze
        
        Returns:
        --------
        dict: Time series analysis results
        """
        print(f"\n📈 TIME SERIES ANALYSIS")
        print(f"Date Column: {date_column}")
        print(f"Value Column: {value_column}")
        print("="*50)
        
        # Convert to datetime if needed
        if self.df[date_column].dtype == 'object':
            self.df[date_column] = pd.to_datetime(self.df[date_column], errors='coerce')
        
        # Sort by date
        ts_df = self.df.sort_values(date_column).copy()
        
        # Basic time series statistics
        ts_results = {
            'date_range': {
                'start': ts_df[date_column].min(),
                'end': ts_df[date_column].max(),
                'duration': ts_df[date_column].max() - ts_df[date_column].min()
            },
            'trend_analysis': {},
            'seasonal_patterns': {}
        }
        
        print(f"Date Range: {ts_results['date_range']['start'].strftime('%Y-%m-%d')} to {ts_results['date_range']['end'].strftime('%Y-%m-%d')}")
        print(f"Duration: {ts_results['date_range']['duration'].days} days")
        
        # Simple trend analysis (linear regression)
        ts_df['date_numeric'] = pd.to_numeric(ts_df[date_column])
        
        try:
            slope, intercept, r_value, p_value, std_err = stats.linregress(
                ts_df['date_numeric'], ts_df[value_column]
            )
            
            ts_results['trend_analysis'] = {
                'slope': slope,
                'r_squared': r_value**2,
                'p_value': p_value,
                'trend_direction': 'Increasing' if slope > 0 else 'Decreasing' if slope < 0 else 'Flat'
            }
            
            print(f"Trend: {ts_results['trend_analysis']['trend_direction']}")
            print(f"R²: {ts_results['trend_analysis']['r_squared']:.3f}")
            
        except Exception as e:
            print(f"Could not perform trend analysis: {str(e)}")
        
        return ts_results
    
    def segment_analysis(self, segment_column: str, analysis_columns: List[str]) -> Dict:
        """
        Analyze data by segments/groups
        
        Parameters:
        -----------
        segment_column : str
            Column to segment/group by
        analysis_columns : list
            Columns to analyze within each segment
        
        Returns:
        --------
        dict: Segment analysis results
        """
        print(f"\n🔍 SEGMENT ANALYSIS")
        print(f"Segmentation Column: {segment_column}")
        print(f"Analysis Columns: {', '.join(analysis_columns)}")
        print("="*50)
        
        segment_results = {}
        
        # Get unique segments
        segments = self.df[segment_column].value_counts()
        
        print(f"Found {len(segments)} segments:")
        for segment, count in segments.head(10).items():
            percentage = (count / len(self.df)) * 100
            print(f"  {segment}: {count:,} records ({percentage:.1f}%)")
        
        # Analyze each segment
        for col in analysis_columns:
            if col in self.df.columns:
                segment_stats = self.df.groupby(segment_column)[col].agg([
                    'count', 'mean', 'median', 'std', 'min', 'max'
                ]).round(3)
                
                segment_results[col] = segment_stats
                
                print(f"\n{col} by {segment_column}:")
                print(segment_stats.head())
        
        return segment_results


# Utility Functions
def load_sample_data() -> pd.DataFrame:
    """
    Generate sample dataset for testing
    
    Returns:
    --------
    pd.DataFrame: Sample dataset
    """
    np.random.seed(42)
    
    n_samples = 1000
    
    sample_data = {
        'customer_id': range(1, n_samples + 1),
        'age': np.random.normal(35, 12, n_samples).astype(int),
        'income': np.random.lognormal(10, 0.5, n_samples).astype(int),
        'spending_score': np.random.normal(50, 20, n_samples),
        'category': np.random.choice(['A', 'B', 'C', 'D'], n_samples, p=[0.3, 0.25, 0.25, 0.2]),
        'region': np.random.choice(['North', 'South', 'East', 'West'], n_samples),
        'purchase_amount': np.random.exponential(100, n_samples),
        'satisfaction_rating': np.random.choice([1, 2, 3, 4, 5], n_samples, p=[0.05, 0.1, 0.2, 0.4, 0.25])
    }
    
    # Add some missing values
    missing_indices = np.random.choice(n_samples, size=int(n_samples * 0.05), replace=False)
    sample_df = pd.DataFrame(sample_data)
    sample_df.loc[missing_indices, 'income'] = np.nan
    
    missing_indices_2 = np.random.choice(n_samples, size=int(n_samples * 0.03), replace=False)
    sample_df.loc[missing_indices_2, 'satisfaction_rating'] = np.nan
    
    return sample_df


def compare_datasets(df1: pd.DataFrame, df2: pd.DataFrame, 
                    dataset1_name: str = "Dataset 1", 
                    dataset2_name: str = "Dataset 2") -> Dict:
    """
    Compare two datasets and highlight differences
    
    Parameters:
    -----------
    df1, df2 : pd.DataFrame
        Datasets to compare
    dataset1_name, dataset2_name : str
        Names for the datasets
    
    Returns:
    --------
    dict: Comparison results
    """
    print(f"\n📊 DATASET COMPARISON: {dataset1_name} vs {dataset2_name}")
    print("="*60)
    
    comparison_results = {
        'basic_comparison': {
            dataset1_name: {'rows': len(df1), 'columns': len(df1.columns)},
            dataset2_name: {'rows': len(df2), 'columns': len(df2.columns)}
        },
        'common_columns': [],
        'unique_columns': {
            dataset1_name: [],
            dataset2_name: []
        },
        'data_type_differences': {}
    }
    
    # Basic comparison
    print(f"{dataset1_name}: {len(df1):,} rows × {len(df1.columns)} columns")
    print(f"{dataset2_name}: {len(df2):,} rows × {len(df2.columns)} columns")
    
    # Column comparison
    cols1, cols2 = set(df1.columns), set(df2.columns)
    common_cols = cols1.intersection(cols2)
    unique_cols1 = cols1 - cols2
    unique_cols2 = cols2 - cols1
    
    comparison_results['common_columns'] = list(common_cols)
    comparison_results['unique_columns'][dataset1_name] = list(unique_cols1)
    comparison_results['unique_columns'][dataset2_name] = list(unique_cols2)
    
    print(f"\nColumns:")
    print(f"  Common: {len(common_cols)}")
    print(f"  Unique to {dataset1_name}: {len(unique_cols1)}")
    print(f"  Unique to {dataset2_name}: {len(unique_cols2)}")
    
    # Data type comparison for common columns
    if common_cols:
        print(f"\nData Type Differences:")
        for col in common_cols:
            type1, type2 = str(df1[col].dtype), str(df2[col].dtype)
            if type1 != type2:
                comparison_results['data_type_differences'][col] = {
                    dataset1_name: type1,
                    dataset2_name: type2
                }
                print(f"  {col}: {type1} vs {type2}")
    
    return comparison_results


# Main execution block
if __name__ == "__main__":
    print("🚀 Universal Data Analysis Framework")
    print("="*50)
    print("A comprehensive framework for automated data analysis")
    print("Compatible with any CSV dataset!")
    print(f"\n👨‍💻 Developed by: Mohamed Makki")
    print(f"📧 Email: makki0749@gmail.com")
    print(f"🐙 GitHub: Mohamed-Makki")
    print("\n📖 Usage Examples:")
    print("1. analyzer, results = run_complete_analysis('your_data.csv')")
    print("2. analyzer = UniversalDataAnalyzer('your_data.csv')")
    print("3. sample_df = load_sample_data()  # For testing")
    print("\n✨ Features:")
    print("• Automated data cleaning and quality assessment")
    print("• Comprehensive statistical analysis")
    print("• Professional visualization suite")
    print("• AI-powered insight generation")
    print("• Advanced analytics extensions")
    print("• Export capabilities (CSV, PNG, PDF, Markdown)")
    print("\nReady to analyze your data! 📊")
    
    # Demonstration with sample data
    print("\n" + "="*60)
    print("🎯 RUNNING DEMONSTRATION WITH SAMPLE DATA")
    print("="*60)
    
    # Generate and analyze sample data
    try:
        print("Generating sample dataset...")
        sample_df = load_sample_data()
        
        print("Starting analysis...")
        demo_analyzer, demo_results = run_complete_analysis(
            data=sample_df, 
            filename="sample_data_demo",
            export_results=True
        )
        
        print("\n🎉 Demonstration completed successfully!")
        print("Check the 'results/' directory for outputs.")
        
    except Exception as e:
        print(f"Demo failed: {str(e)}")
        print("Framework is ready for your data!")
        


