# Pre-Analysis Data Cleaning Checklist

Clean data prevents silent errors in *p*-values, regression slopes, and summary statistics.

---

## 1. Structural & Schema Checks
- [ ] **Consistent headers:** No trailing spaces, duplicate column names, or mixed casing.
- [ ] **Correct data types:** Numeric columns contain no currency symbols (`$`), commas (`1,200`), or placeholder strings (`"N/A"`, `"null"`, `"--"`).
- [ ] **Standardized dates:** Convert mixed date formats (`MM/DD/YYYY` vs `DD/MM/YYYY`) to ISO-8601 (`YYYY-MM-DD`).

## 2. Duplicates & Categorical Normalization
- [ ] **Exact duplicates:** Identify and remove duplicate records (`df.drop_duplicates()`).
- [ ] **Fuzzy/whitespace duplicates:** Trim whitespace and unify casing (`"USA"`, `"usa"`, `"U.S.A."`).

## 3. Missing Data Assessment
- [ ] **Quantify missingness per column** before dropping rows.
- [ ] **Identify mechanism:**
  - **MCAR** (Missing Completely at Random): Safe for listwise deletion if $< 5\%$.
  - **MAR** (Missing at Random): Prefer multiple imputation or model-based handling.
  - **MNAR** (Missing Not at Random): Deletion introduces bias; document explicitly.

## 4. Outlier Detection Rules
- **IQR Rule (Skewed data):** Flag points outside $[Q_1 - 1.5 \cdot \text{IQR},\; Q_3 + 1.5 \cdot \text{IQR}]$.
- **Z-Score Rule (Symmetric data):** Flag points with $|z| > 3.0$.
- **Never delete blindly:** Confirm whether an outlier is a data-entry error or a genuine extreme observation.

---

## Interactive Browser Tools
- **Clean CSV/Excel files locally in browser:** [Online Data Cleaning Tool](https://datatistics.app/clean-data)
- **Quick summary stats & missingness check:** [Analyze CSV Online](https://datatistics.app/analyze-csv-online)
