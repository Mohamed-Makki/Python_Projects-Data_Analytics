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