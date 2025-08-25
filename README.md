# -utility-WP-Title-category
from the file xml WP create a csv with title and category and link

# WordPress XML Post Extractor & Category Mapper

This project contains a Python script and generated output files that transform a WordPress XML export (WXR) into a structured CSV, ready for import back into WordPress or further analysis.

## 🔎 Main Features

1. **Parse WordPress XML export (WXR)**  
   - Extracts only items with `wp:post_type = post`.  
   - Collects: `post_id`, `title`, `url`, `date`, `status`, categories, and tags.

2. **Cleaning and normalization**  
   - Deduplicates categories and tags while preserving order.  
   - Removes empty or duplicate entries.  

3. **Generate final CSV for WordPress import**  
   - Columns:  
     - `title`  
     - `main_category` → always set to **Articles of Psychology** (can be changed)  
     - `subcategories` → one or more subcategories, separated by `|`  
     - `tags`

4. **Support reports**  
   - `report_articles_without_subcategory.csv` → list of articles with only the main category, no subcategory assigned.  
   - `report_subcategory_distribution.csv` → frequency counts of subcategories, useful for taxonomy validation.

## 📂 Generated Files

- `wp_import_categories_articles.csv`  
  CSV ready for WordPress import (e.g. via WP All Import).

- `report_articles_without_subcategory.csv`  
  Articles without any subcategory assigned.  

- `report_subcategory_distribution.csv`  
  Statistics of subcategories present in the dataset.  

## 🚀 Usage

1. Export your content from WordPress as XML (`Tools > Export > All Content`).  
2. Run the Python script to transform the XML into CSV.  
3. Use the generated `wp_import_categories_articles.csv` for re-import or reassigning categories/tags in WordPress.  
4. Review the reports to refine and optimize your taxonomy.  

## ⚙️ Requirements

- Python 3.8+  
- Libraries: `pandas`, `csv`, `xml.etree.ElementTree`

## ▶️ Example command

```bash
python extract.py origine.xml
