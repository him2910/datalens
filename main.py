import logging
from src.auto_eda.analyzer import DataAnalyzer

# Setup basic logging so we can see output
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

# Run the analyzer
analyzer = DataAnalyzer("https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv")
results = analyzer.run()

print("\n--- OVERVIEW ---")
print(results["overview"])

print("\n--- DTYPES ---")
for item in results["dtypes"]:
    print(item)

print("\n--- MISSING ---")
for item in results["missing"]:
    print(item)

print("\n--- STATISTICS ---")
# Save stats as a quick HTML file to preview
with open("output/stats_preview.html", "w") as f:
    f.write(f"""
    <html>
    <body>
    {results['stats']}
    </body>
    </html>
    """)
print("Stats saved to output/stats_preview.html")