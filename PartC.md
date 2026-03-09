````markdown
# Python File Handling & JSON — Answers

---

# Q1 — Conceptual

## Difference Between `json.load()` and `json.loads()`

### 1️⃣ `json.load()`

**Definition**

`json.load()` reads JSON data **directly from a file object** and converts it into a Python dictionary or list.

**Syntax**

```python
json.load(file_object)
````

**When to Use**

Use `json.load()` when the JSON data is stored in a **file on disk**.

**Example**

```python
import json

with open("data.json", "r") as f:
    data = json.load(f)

print(data["name"])
```

**Real-World Example**

A data analyst reading a configuration file:

```
config.json
```

```json
{
  "database": "sales_db",
  "host": "localhost",
  "port": 5432
}
```

Python application loads it:

```python
with open("config.json") as f:
    config = json.load(f)
```

Used in:

* application configuration
* reading API cache files
* loading datasets

---

### 2️⃣ `json.loads()`

**Definition**

`json.loads()` converts a **JSON formatted string** into a Python dictionary or list.

**Syntax**

```python
json.loads(string)
```

**When to Use**

Use `json.loads()` when JSON data is already available as a **string in memory**.

**Example**

```python
import json

json_string = '{"name": "Avi", "age": 22}'

data = json.loads(json_string)

print(data["name"])
```

**Real-World Example**

Parsing an API response:

```python
response = '{"product": "Laptop", "price": 50000}'

product_data = json.loads(response)
```

Common in:

* API responses
* message queues
* web applications

---

### Summary

| Function       | Input       | Use Case             |
| -------------- | ----------- | -------------------- |
| `json.load()`  | File object | Reading JSON files   |
| `json.loads()` | JSON string | Parsing JSON strings |

---

# Q2 — Coding

## Find Large Files Using `pathlib`

### Requirements

* recursive search
* filter files larger than given size
* return `(filename, size_in_mb)`
* sorted by size descending

### Implementation

```python
from pathlib import Path

def find_large_files(directory, size_mb):

    path = Path(directory)

    results = []

    for file in path.rglob("*"):
        if file.is_file():

            size = file.stat().st_size / (1024 * 1024)

            if size > size_mb:
                results.append((file.name, round(size, 2)))

    results.sort(key=lambda x: x[1], reverse=True)

    return results
```

### Example

```python
files = find_large_files("data", 5)

print(files)
```

Output

```
[
 ('sales_backup.csv', 12.4),
 ('transactions.json', 9.7)
]
```

---

# Q3 — Debug / Analyze

## Fixed Implementation

Issues fixed:

* Added `import csv`
* Added `newline=''`
* Skipped header rows after first file

### Correct Code

```python
import csv

def merge_csv_files(file_list):

    all_data = []
    header_saved = False

    for filename in file_list:

        with open(filename, "r", newline="") as f:

            reader = csv.reader(f)

            header = next(reader)

            if not header_saved:
                all_data.append(header)
                header_saved = True

            for row in reader:
                all_data.append(row)

    with open("merged.csv", "w", newline="") as f:

        writer = csv.writer(f)

        writer.writerows(all_data)

    return len(all_data)
```

---

### Example Usage

```python
files = ["data1.csv", "data2.csv", "data3.csv"]

rows_written = merge_csv_files(files)

print("Total rows written:", rows_written)
```

---

# Final Result

The corrected implementation:

* prevents blank lines on Windows
* avoids duplicate headers
* properly imports required module
* merges CSV files correctly

