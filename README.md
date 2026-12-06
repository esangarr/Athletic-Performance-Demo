# 🏃‍♂️ Athletic Performance Demo

A Python application designed for tracking, analyzing, and visualizing daily physical performance, wellness, and fatigue levels. It uses structured JSON storage and leverages `pandas` DataFrames and `matplotlib` to perform vectorized calculations, time-series filtering, statistical aggregations, visual reporting (weekly, monthly, annual), and CSV data exports.

---

## 📋 Key Features

* **Daily Wellness Tracking:** Evaluation of 4 key metrics (Sleep, Appetite, Mood, and Muscle Load) on a scale from 1 to 10 (total daily score ranging from 4 to 40).
* **DataFrame-Driven Analytics (`pandas`):** Dynamic conversion of raw JSON logs into structured DataFrames for vectorized operations, boolean date-mask filtering, and `groupby` aggregations.
* **Smart Handling of Missing Data:** Proportional imputation (`mean(axis=1, skipna=True) * 4`) ensures days with missing entries (`null`/`NaN`) remain statistically valid without distorting charts.
* **Consistent Visualizations (`matplotlib`):** Standardized weekly, monthly, and annual line charts with a fixed Y-axis (`0 - 40`) and a dashed red fatigue threshold line at `Y = 20`.
* **CSV Export:** Direct export of filtered monthly or annual DataFrames into Excel-compatible `.csv` files (`Datos del mes MM-YYYY.csv`).

---

## 📊 Evaluation Scale (Metrics Table)

Each day, 4 categories are rated from **1 to 10**, where **1** represents the optimal state (lowest fatigue) and **10** represents the critical state (maximum fatigue). The daily sum ranges between **4 and 40 points**.

| Score | Sleep (`Sueño`) | Appetite (`Apetito`) | Mood (`Ánimo`) | Muscle Load (`Carga Muscular`) |
| :---: | :--- | :--- | :--- | :--- |
| **10** | Sleepless night | Completely no appetite | Listless | Extreme |
| **9** | Barely slept | Quite low appetite | Unmotivated | Extremely heavy |
| **8** | Very restless | No appetite | Very apathetic | Very heavy |
| **7** | Restless | Forced myself to eat | Apathetic | Heavy |
| **6** | Woke up occasionally | Regular | Somewhat apathetic | Somewhat heavy |
| **5** | Light sleep | Some appetite | Normal | Moderate |
| **4** | Regular | Good appetite | Motivated | Light |
| **3** | Good | High appetite | Very motivated | Very light |
| **2** | Deep | Very high appetite | Overly motivated | Extremely light |
| **1** | Very deep | Ravenous appetite | Euphoric | Imperceptible |

---

## 🏗️ Data Architecture & Processing Pipeline

### 1. JSON to DataFrame Ingestion (`registro_calendario.json`)
Daily records are stored indexed by date in `YYYY-MM-DD` format (with missing entries saved as `null`) and dynamically flattened into a `pandas.DataFrame` where each row represents a single date and columns map directly to the 4 wellness metrics.

```json
{
  "2026-11-11": {
    "sueno": { "valor_numerico": 3, "descripcion": "Bueno" },
    "apetito": { "valor_numerico": 1, "descripcion": "Muchisimo apetito" },
    "animo": { "valor_numerico": 5, "descripcion": "Normal" },
    "carga": { "valor_numerico": 8, "descripcion": "Muy fuerte" }
  },
  "2026-11-12": {
    "sueno": { "valor_numerico": 6, "descripcion": "Desperte a veces" },
    "apetito": { "valor_numerico": null, "descripcion": null },
    "animo": { "valor_numerico": 3, "descripcion": "Muy motivado" },
    "carga": { "valor_numerico": 7, "descripcion": "Fuerte" }
  }
}
```

### 2. Vectorized Operations & Missing Data Imputation
Instead of iterating row-by-row with manual loops, the pipeline applies vectorized `pandas` operations across DataFrame columns:

* **Proportional Imputation (`skipna=True`):** Missing entries (`null`) are parsed as `NaN`. Rather than dropping the entire day or treating `NaN` as `0` (which would artificially deflate the daily score), the daily total is computed by averaging available metrics across `axis=1` and scaling back to the 40-point scale:
  ```python
  metrics = ['Sueño', 'Apetito', 'Ánimo', 'Carga Muscular']
  df['Total_Diario'] = df[metrics].mean(axis=1, skipna=True) * 4
  ```
* **CSV Reporting (`to_csv`):** Filtered DataFrames can be exported directly into clean `.csv` files (`df.to_csv(f'Datos del mes {month:02d}-{year}.csv', index=False)`) for external spreadsheet analysis.

### 3. Time-Series Filtering & Aggregations
Date strings are cast into native `datetime64` objects via `pd.to_datetime()`, enabling vectorized slicing without manual calendar loops:

* **Weekly Filtering (`pd.Timedelta`):** Calculates exact Monday-to-Sunday boundaries from any reference date using `weekday()` and `pd.Timedelta`, applying a boolean mask to isolate the target 7-day window without splitting weeks across December–January boundaries.
* **Monthly Filtering (`.dt` Accessor):** Uses vectorized `.dt.month` and `.dt.year` boolean masks alongside `.sort_values(by='Fecha')` to extract chronological daily records.
* **Annual Aggregation (`groupby` & `reindex`):** Groups records by `.dt.month`, computes monthly means, and applies `.reindex(range(1, 13))` without `fill_value=0`. Empty months remain as `NaN` so `matplotlib` stops the line cleanly instead of plotting a false drop to zero.

---

## 📈 Visualization Engine (`matplotlib`)

All charts are rendered using `matplotlib.pyplot` with standardized visual parameters for cross-timeframe comparability:

* **Fixed Y-Axis Scale (`plt.ylim(0, 40)`):** Locks the vertical axis to the theoretical daily score range (`4–40`), preventing auto-scaling from exaggerating minor fluctuations.
* **Fatigue Threshold Line (`plt.axhline`):** Draws a dashed horizontal reference line at `Y = 20` (`color='red'`, `linestyle='--'`) to visually separate optimal recovery zones (`< 20`) from accumulated fatigue/overload zones (`> 20`).
* **Dynamic X-Axis Mapping (`plt.xticks`):** Maps sequential integer positions (`range(len(df))`) to readable labels extracted from the DataFrame—day initials (`L, M, M, J, V, S, D`) for weekly views, day numbers (`.dt.day.astype(str)`) for monthly views, and month abbreviations (`Ene–Dic`) for annual views.

---

## ⚙️ Requirements & Installation

### Prerequisites
* Python 3.8 or higher
* `pip` (Python package manager)

### Installation Steps

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/esangarr/Athletic-Performance-Demo.git](https://github.com/esangarr/Athletic-Performance-Demo.git)
   cd Athletic-Performance-Demo
   ```

2. **(Optional) Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS / Linux:
   source venv/bin/activate
   ```

3. **Install the required dependencies:**
   ```bash
   pip install pandas matplotlib
   ```

---

## 📖 User Manual

### 1. Running the Program
Execute the main script from your terminal:
```bash
python performance.py
```

### 2. Interpreting the Charts
* **Y-Axis (Total Score / Fatigue):** Ranges from `0` to `40`.
* **Dashed Red Line (`Y = 20`):** Marks the mid-level fatigue threshold.
  * **Below 20:** Good recovery level and optimal physical/mental state.
  * **Above 20:** Sign of accumulated fatigue, stress, or muscle overload; prioritizing rest is recommended.

### 3. Available Report Views & Exports
* **Weekly View:** Enter a reference date (`YYYY-MM-DD`). The system automatically calculates the full Monday-to-Sunday range corresponding to that date and displays day initials (`L, M, M, J, V, S, D`) on the X-axis.
* **Monthly View:** Enter the month number (`1-12`) and year (`YYYY`). Displays the daily progression labeled by the day of the month.
* **Annual View:** Enter the year (`YYYY`). Groups records by month and plots the monthly average from January to December.
* **CSV Export:** Select the export option to generate `.csv` files formatted as `Datos del mes MM-YYYY.csv`, ready for Microsoft Excel or Google Sheets.

---

## 🛠️ Technologies Used

* **Python 3**
* **Pandas:** DataFrame structuring, vectorized calculations, time-series filtering, and aggregations.
* **Matplotlib:** Statistical chart rendering.
* **JSON:** Structured record persistence.