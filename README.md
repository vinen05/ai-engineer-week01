# AI Engineering Learning Week 01

## Overview
Welcome to AI Engineering Learning Week 01! This repository contains structured learning materials, hands-on exercises, and practical mini-projects covering **NumPy** and **Pandas** foundations, array manipulations, statistical analysis, and data cleaning techniques.

---

## 📚 Learning Plan

### Day 1: NumPy Fundamentals
**Location:** `numpy_learning/`

- **`day_one_learning/day_one_learning.py`**
  - Creating 1D and 2D NumPy arrays
  - Array arithmetic operations (addition, subtraction, multiplication, division, power)
  - Vectorized math functions (`sqrt`, `ceil`, `floor`)
  - Practical example: Calculating area of a circle
  - Slicing and conditional array filtering
  - Random number generation and statistical metrics

- **`exercise/day_one_exercise.py`**
  - Dataset: Simulated 30-day daily sales dataset (₹1,000 - ₹10,000 range)
  - Analysis: Total sales, average daily sales, best/worst performing days
  - Conditional filtering: Days exceeding ₹5,000 and below ₹3,000

**Run Day 1 scripts:**
```bash
python numpy_learning/day_one_learning/day_one_learning.py
python numpy_learning/exercise/day_one_exercise.py
```

---

### Day 2: Advanced NumPy Operations & Multi-Product Analytics
**Location:** `numpy_learning/`

- **`day_two_learning/day_two_learning.py`**
  - **Broadcasting:** Operations between 1D and 2D arrays with different shapes
  - **Array Manipulation:** Reshaping and modifying array structures
  - **Insertion (`np.insert`):** Adding elements to 1D and 2D arrays along specific axes (`axis=0`)
  - **Concatenation (`np.concatenate`):** Merging multiple arrays into a single array
  - **Deletion (`np.delete`):** Removing elements or rows/columns along array axes

- **`exercise/day_two_exercise.py`**
  - Dataset: 5 products across 30 days of revenue (simulated matrix with seed 42)
  - **Revenue Analysis:** Product total revenue and percentage contribution to overall sales
  - **Product Ranking:** Sorting products by revenue using `np.argsort`
  - **Performance Extrema:** Identifying best (`np.argmax`) and lowest (`np.argmin`) revenue products
  - **Daily Analytics:** Total daily revenue, overall average daily revenue, and threshold filtering (>₹30,000)
  - **Matrix Coordinates:** Locating highest single-day revenue across all products via `np.unravel_index`
  - **Growth Analysis:** Calculating day-to-day revenue growth/decline using `np.diff`
  - **Volatility & Consistency:** Standard deviation per product and per day to detect most/least consistent performers
  - **Period Comparison:** 1st 15 days vs. last 15 days overall and per-product revenue growth percentage
  - **Discount Simulation:** Modeling a 10% product discount and evaluating revenue impact

**Run Day 2 scripts:**
```bash
python numpy_learning/day_two_learning/day_two_learning.py
python numpy_learning/exercise/day_two_exercise.py
```

---

### Mini-Project: Indian Employee Data Cleaning Pipeline
**Location:** `numpy_learning/learning_project/`

- **`data_clean.py`**
  - Raw Dataset: `indian_employee_data.csv`
  - Cleaned Output: `cleaned_indian_employee_data.csv`
  - **Cleaning Steps:**
    - Detecting and counting missing values (`NaN`) and infinite values (`np.inf`, `-np.inf`)
    - Removing duplicate employee records
    - Handling invalid data: replacing negative salary entries with column mean via `np.where`
    - Imputing missing numerical fields (Salary, Performance Rating, Experience) using mean
    - Imputing missing categorical values using mode (`.mode().iloc[0]`)
    - **Outlier Detection:** Removing salary outliers using the 3 Standard Deviation ($3\sigma$) rule
    - Rounding metrics, resetting indexes, and exporting the clean CSV

**Run Data Cleaning project:**
```bash
python numpy_learning/learning_project/data_clean.py
```

---

### Day 3: Pandas Fundamentals & Advanced Filtering
**Location:** `pandas_learning_and_excersize/intro_to_pandas/`

- **`creating_dataframe.ipynb`**
  - Creating DataFrames from NumPy arrays, lists, and dictionaries
  - Reading CSV files (`StudentsPerformance.csv`)
  - Inspection methods (`head`, `tail`, `shape`, `dtypes`, `info()`, `describe()`)

- **`one_column_dataframe.ipynb`**
  - Selecting single columns and understanding `pandas.Series` structures

- **`filtering_dataframe/filtering_dataframe.ipynb`**
  - Dataset: Laptop price data (`laptop_price.csv`)
  - Boolean filtering: Multi-condition selection (AND `&`, OR `|`)
  - Conditional column creation using `np.where()` and multi-category classification with `np.select()`
  - Value matching using `.isin()` and frequency distribution via `.value_counts()`

**Run Pandas Jupyter notebooks:**
```bash
cd pandas_learning_and_excersize/intro_to_pandas

jupyter notebook creating_dataframe.ipynb
jupyter notebook one_column_dataframe.ipynb
jupyter notebook filtering_dataframe/filtering_dataframe.ipynb
```

---

## 📁 Project Structure

```
ai-engineer-week01/
├── numpy_learning/                          # NumPy Learning & Projects
│   ├── day_one_learning/
│   │   └── day_one_learning.py             # Day 1: Array creation, math functions, slicing
│   ├── day_two_learning/
│   │   └── day_two_learning.py             # Day 2: Broadcasting, insert, delete, concatenate
│   ├── exercise/
│   │   ├── day_one_exercise.py             # Day 1 Exercise: 30-day sales data analysis
│   │   └── day_two_exercise.py             # Day 2 Exercise: 5-product sales, growth & volatility
│   └── learning_project/                   # Mini-Project: Employee Data Cleaning
│       ├── indian_employee_data.csv        # Raw dataset
│       ├── data_clean.py                   # Data cleaning pipeline script
│       └── cleaned_indian_employee_data.csv # Output cleaned dataset
│
├── pandas_learning_and_excersize/           # Pandas Learning & Notebooks
│   └── intro_to_pandas/
│       ├── creating_dataframe.ipynb         # DataFrame basics & CSV loading
│       ├── one_column_dataframe.ipynb       # Series selection & analysis
│       ├── filtering_dataframe/
│       │   ├── filtering_dataframe.ipynb    # Advanced filtering & conditional logic
│       │   └── laptop_price.csv            # Laptop dataset
│       └── StudentsPerformance.csv         # Student performance dataset
│
├── README.md                                # Project documentation
└── requirements.txt                         # Python dependencies
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- pip (Python package manager)

### Setup
1. Clone the repository
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Core Dependencies
- **NumPy**: `numpy==2.5.5` - Numerical computing & matrix operations
- **Pandas**: `pandas==3.1.1` - Data structures & analysis
- **Jupyter**: `jupyterlab==4.6.6` - Interactive notebook environment

---

## 📖 Learning Objectives

By completing Week 01, you will master:
- ✅ **NumPy Array Fundamentals:** 1D & 2D array creation, vectorized math, slicing, and indexing
- ✅ **Array Manipulation:** Broadcasting, inserting (`np.insert`), deleting (`np.delete`), and concatenating (`np.concatenate`)
- ✅ **Advanced Matrix Analytics:** Multidimensional analysis, sorting (`np.argsort`), coordinate lookup (`np.unravel_index`), growth metrics (`np.diff`), and standard deviation/volatility checks
- ✅ **Data Cleaning Pipeline:** Detecting missing/infinite values, deduplication, mean/mode imputation, and $3\sigma$ outlier filtering
- ✅ **Pandas Operations:** DataFrame/Series creation, boolean filtering, conditional assignments (`np.where`, `np.select`), and CSV data processing

---

**Subject:** AI Engineering Week 01 - NumPy & Pandas Fundamentals
