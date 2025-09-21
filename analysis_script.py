# analysis_script.py - CORD-19 metadata analysis (for sample dataset)
import pandas as pd
import matplotlib.pyplot as plt
import re
from collections import Counter
from pathlib import Path

DATA_PATH = Path("cord19_sample/metadata_sample.csv")
OUTPUT_DIR = Path("cord19_analysis_outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH, parse_dates=['publish_time'])
df['title'] = df['title'].fillna('')
df['abstract'] = df['abstract'].fillna('')
df['year'] = df['publish_time'].dt.year

# Word counts
df['title_word_count'] = df['title'].astype(str).apply(lambda s: len(re.findall(r"\w+", s)))
df['abstract_word_count'] = df['abstract'].astype(str).apply(lambda s: len(re.findall(r"\w+", s)))

# Publications by year
year_counts = df['year'].value_counts().sort_index()
plt.figure(figsize=(8,4))
plt.bar(year_counts.index, year_counts.values)
plt.title('Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of publications')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / 'publications_by_year.png')
plt.close()

# Top journals
top_journals = df['journal'].value_counts().head(10)
plt.figure(figsize=(8,5))
top_journals.plot.bar()
plt.title('Top Journals (Top 10)')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / 'top_journals.png')
plt.close()

# Top words in titles
stopwords = set([
    'the','and','of','in','to','a','for','on','with','from','by','an','is','are','as','be','this','that','using',
    'study','analysis','data','case','cases','impact','new','disease','covid','covid19','coronavirus','sarscov2','sars-cov-2','cov-19'
])
words = []
for t in df['title'].astype(str):
    for w in re.findall(r"\b[a-zA-Z]{2,}\b", t.lower()):
        if w not in stopwords:
            words.append(w)
cnt = Counter(words)
top_words = cnt.most_common(20)
words_df = pd.DataFrame(top_words, columns=['word','count'])
plt.figure(figsize=(10,5))
plt.bar(words_df['word'], words_df['count'])
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig(OUTPUT_DIR / 'top_title_words.png')
plt.close()

# Save brief report
report = f"""CORD-19 Sample Dataset Analysis Report
Dataset: {DATA_PATH.name}
Rows: {df.shape[0]}, Columns: {df.shape[1]}

Publications by Year:
{year_counts.to_string()}

Top Journals:
{top_journals.to_string()}

Top Title Words:
{words_df.to_string(index=False)}
"""

with open(OUTPUT_DIR / 'brief_report.txt', 'w', encoding='utf-8') as f:
    f.write(report)

print('Analysis complete. Outputs saved to', OUTPUT_DIR)
