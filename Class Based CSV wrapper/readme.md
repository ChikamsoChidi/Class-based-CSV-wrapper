## CSV-Wrapper

A lightweight, class-based Python utility designed to make CSV manipulation as intuitive as working with native lists and dictionaries. By encapsulating the `csv` module, this wrapper provides a clean interface for data access, transformation, and persistence.

---

### Key Features

* **Dunder-Powered Indexing:** Access data rows using integers or entire columns using header names via the `[]` operator.
* **On-the-Fly Transposition:** Easily swap rows and columns with a single method call for matrix-like data manipulation.
* **Automatic Resource Management:** Utilizes Python context managers to ensure files are handled safely during read and write operations.
* **Smart Previews:** A custom string representation allows you to peek at the first 10 rows of your data directly in the console.

---

### Installation

Simply include the `CSV_wrapper` class in your project. It requires only the Python standard library.

```python
import csv

```

---

### Usage

#### Initialization

Load a CSV file into a managed object:

```python
data = CSV_wrapper("Salary_Data.csv")

```

#### Data Access

The wrapper implements `__getitem__` to allow flexible data retrieval:

```python
# Access the first row of data (skipping the header)
first_row = data[0]

# Access an entire column by name
salaries = data["Salary"]

```

#### Manipulation and Saving

Add new records or restructure the data entirely:

```python
# Add a new row (must match column count)
data.add(["Alice", "Data Scientist", "120000"])

# Transpose the entire dataset
data.transpose()

# Persist changes back to the file
data.save()

```

---

### Technical Implementation Details

* **`__init__`**: Loads the file immediately into memory as a list of lists.
* **`__str__`**: Provides a comma-separated preview of the top 10 rows.
* **`transpose`**: Swaps the axes of the data, updating the internal `csv_list` and `columns` reference.
* **`add`**: Includes validation to ensure new data aligns with the existing header structure.