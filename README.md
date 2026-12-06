# 🏃‍♂️ Athletic Performance Demo

A Python application designed for tracking, analyzing, and visualizing daily physical performance, wellness, and fatigue levels. It uses structured JSON storage and leverages the power of `pandas` and `matplotlib` to generate weekly, monthly, and annual visual reports, as well as CSV data exports.

---

## 📋 Key Features

* **Daily Wellness Tracking:** Evaluation of 4 key metrics (Sleep, Appetite, Mood, and Muscle Load) on a scale from 1 to 10.
* **Lightweight Storage:** Data persistence in JSON format (`registro_calendario.json`), dynamically converted into `pandas` DataFrames for analysis.
* **Consistent Visualizations (`matplotlib`):**
  * **Weekly Chart:** Accurate calculation of full weeks (Monday to Sunday) using `pd.Timedelta`, preventing week splits across month or year boundaries.
  * **Monthly Chart:** Detailed day-by-day view of a specific month and year.
  * **Annual Chart:** Monthly averages from January to December, keeping clean gaps (`NaN`) in months without records to avoid artificial drops to zero.
  * **Fatigue Threshold:** Fixed Y-axis scale (`0 - 40`) with a dashed red reference line at `Y = 20` to quickly identify high-fatigue days or periods.
* **Smart Handling of Missing Data:** If a metric is missing on a given day (`null`/`NaN`), the system calculates the average of the available metrics and scales it proportionally (`mean * 4`) to maintain statistical integrity without distorting the chart.
* **CSV Export:** Generation of Excel-compatible `.csv` files for external analysis.

---

## 📊 Evaluation Scale (Metrics Table)

Each day, 4 categories are rated from **1 to 10**, where **1** represents the optimal state (lowest fatigue) and **10** represents the critical state (maximum fatigue). The daily sum ranges between **4 and 40 points**.

| Score | Sleep | Appetite | Mood | Muscle Load |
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

## ⚙️ Requirements & Installation

### Prerequisites
* Python 3.8 or higher.
* `pip` (Python package manager).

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

## 🗂️ Data Structure (`registro_calendario.json`)

Data is stored indexed by date in `YYYY-MM-DD` format. If any metric was not recorded on a given day, it is saved as `null`.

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

---

## 📖 User Manual

### 1. Running the Program
Run the main script from your terminal:
```bash
python performance.py
```

### 2. Interpreting the Charts
* **Y-Axis (Total Score / Fatigue):** Ranges from `0` to `40`.
* **Dashed Red Line (`Y = 20`):** Marks the mid-level fatigue threshold.
  * **Below 20:** Good recovery level and optimal physical/mental state.
  * **Above 20:** Sign of accumulated fatigue, stress, or muscle overload; prioritizing rest is recommended.

### 3. Available Report Views
* **Weekly View:** Enter a reference date (`YYYY-MM-DD`). The system automatically calculates the full Monday-to-Sunday range corresponding to that date and displays day initials (`L, M, M, J, V, S, D`) on the X-axis.
* **Monthly View:** Enter the month number (`1-12`) and year (`YYYY`). Displays the daily progression labeled by the day of the month.
* **Annual View:** Enter the year (`YYYY`). Groups records by month and plots the monthly average from January to December.

### 4. Exporting Data
The system allows exporting filtered DataFrames (such as records for a specific month) into `.csv` files formatted as `Datos del mes MM-YYYY.csv`, ready to be opened in Microsoft Excel or Google Sheets.

---

## 🧠 Technical Notes on Data Processing

* **Proportional Imputation of Nulls:** To prevent an empty field (`NaN`) from invalidating the entire daily sum or causing a false drop on the chart, the daily score is calculated as:
  ```python
  df['Total_Diario'] = df[['Sueño', 'Apetito', 'Ánimo', 'Carga Muscular']].mean(axis=1, skipna=True) * 4
  ```
* **Continuity Across Year Boundaries:** In the weekly view, filtering is performed by calculating exact boundaries with `pd.Timedelta` instead of relying on the ISO week number, preventing weeks shared between December and January from splitting.

---

## 🛠️ Technologies Used

* **Python 3**
* **Pandas:** Time-series manipulation, vectorized filtering, and aggregations.
* **Matplotlib:** Statistical chart generation.
* **JSON:** Structured record storage.