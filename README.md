# AI Engineering Learning Week 01

## Overview
Welcome to AI Engineering Learning Week 01! This repository contains structured learning materials and practical exercises covering NumPy and Pandas foundations.

## 📚 Learning Plan

### Day 1: NumPy Fundamentals
**Location:** `numpy_learning/`

- **`day_one_learning/day_one_learning.py`**
  - Creating one-dimensional and two-dimensional arrays
  - Array arithmetic operations (addition, subtraction, multiplication, division, power)
  - Vectorized math functions (sqrt, ceil, floor)
  - Practical example: Calculating area of a circle
  - Slicing and filtering arrays
  - Generate random numbers and statistical analysis
  - Exercises: Mean/median analysis, random number generation, conditional counting

- **`exercise/day_one_exercise.py`**
  - Dataset: Simulated 30-day sales data (₹1,000 - ₹10,000 range)
  - Analysis: Total sales, average daily sales, best/worst performing days
  - Conditional filtering: Days above ₹5,000 and below ₹3,000
  - Future: 90-day analysis with weekly breakdown

**Run Day 1 exercises:**
```bash
python numpy_learning/day_one_learning/day_one_learning.py
python numpy_learning/exercise/day_one_exercise.py
```

---

### Day 2: Pandas Fundamentals
**Location:** `pandas_learning_and_excersize/intro_to_pandas/`

- **`creating_dataframe.ipynb`**
  - Creating dataframes from arrays (NumPy and lists)
  - Creating dataframes from dictionaries
  - Reading CSV files (StudentsPerformance.csv)
  - DataFrame inspection methods (head, tail, shape, index, columns, dtypes, info(), describe())
  - Getting data types and rounding values

- **`one_column_dataframe.ipynb`**
  - Selecting a single column using `[]` brackets
  - Understanding pandas.Series data type

- **`filtering_dataframe/filtering_dataframe.ipynb`**
  - Dataset: Laptop price data (laptop_price.csv)
  - Boolean filtering: Row selection with conditions
  - Conditional column creation with `np.where()`
  - Multiple condition filtering (AND, OR operators)
  - Multi-category classification with `np.select()`
  - Column value checking with `.isin()` method
  - Data analysis with value_counts()

**Run Day 2 Jupyter notebooks:**
```bash
# Navigate to Day 2 folder
cd pandas_learning_and_excersize/intro_to_pandas

# Run notebooks
jupyter notebook creating_dataframe.ipynb
jupyter notebook one_column_dataframe.ipynb
jupyter notebook filtering_dataframe/filtering_dataframe.ipynb
```

---

## 📁 Project Structure

```
ai-engineer-week01/
├── numpy_learning/                          # Day 1: NumPy
│   ├── day_one_learning/
│   │   └── day_one_learning.py             # NumPy tutorials
│   └── exercise/
│       └── day_one_exercise.py             # Sales dataset exercise
│
├── pandas_learning_and_excersize/           # Day 2: Pandas
│   └── intro_to_pandas/
│       ├── creating_dataframe.ipynb         # DataFrame creation tutorials
│       ├── one_column_dataframe.ipynb       # Column selection basics
│       ├── filtering_dataframe/
│       │   ├── filtering_dataframe.ipynb    # Advanced filtering with laptop data
│       │   └── laptop_price.csv            # Laptop pricing dataset
│       ├── one_column_dataframe.ipynb
│       └── StudentsPerformance.csv         # Student performance dataset
│
└── requirements.txt                         # Python dependencies
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- pip (Python package manager)

### Setup
1. Clone the repository
2. Create and activate virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Dependencies
The project requires:
- **NumPy**: `numpy==2.5.5` - Numerical computing
- **Pandas**: `pandas==3.1.1` - Data manipulation and analysis
- **Jupyter**: `jupyterlab==4.6.6` - Interactive notebook environment
- **Matplotlib**: `matplotlib==3.11.2` - Data visualization (for extensions)

---

## 📖 Learning Objectives

By the end of Week 01, you will be able to:
- ✅ Create and manipulate NumPy arrays of various dimensions
- ✅ Perform vectorized mathematical operations
- ✅ Apply statistical functions and generate random data
- ✅ Create and filter pandas DataFrames
- ✅ Load and inspect CSV datasets
- ✅ Perform conditional filtering and create derived columns
- ✅ Analyze datasets using statistical methods

---

## 🎯 Next Steps

After completing Week 01:
- Week 2: Data Visualization with Matplotlib/Seaborn
- Week 3: Advanced Pandas (grouping, merging, pivot tables)
- Week 4: Web scraping and real-time data

---

## 📝 Notes

- All Day 2 notebooks use `StudentsPerformance.csv` (student exam scores) and `laptop_price.csv` (laptop pricing data)
- Use `np.random.seed(42)` for reproducible random number generation
- NumPy operations are vectorized for performance
- Pandas dataframes use 0-based indexing

---

**Created:** December 2026
**Subject:** AI Engineering Week 01 - NumPy & Pandas Fundamentals