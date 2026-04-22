# 🐍 Python for AI — Day 1 Summary

> **Topic:** Introduction to Python, development setup, and basic syntax.

---

## 🤔 Why Python for AI?

Python is the go-to language for AI because of its:
- **Simplicity & readability** — easy to write and understand
- **Rich ecosystem of libraries** purpose-built for AI/ML
- **Supportive community**

### Key Libraries by Use Case

| Use Case | Libraries |
|----------|-----------|
| Machine Learning | `scikit-learn` |
| Deep Learning | `TensorFlow`, `PyTorch` |
| Data Science | `Pandas`, `Matplotlib`, `NumPy` |
| NLP | `NLTK`, `spaCy`, `Transformers` |
| Automation | Python's built-in simplicity |

---

## 🛠️ Development Environment Setup

### 1. Install Python
- Download from [python.org](https://python.org) → Downloads
- **Windows:** Check ✅ *"Add Python to PATH"* during installation
- Verify install: open terminal/cmd → type `python` → try `print("Hello World")`

### 2. Install Jupyter Notebooks
```bash
pip install jupyter   # install
jupyter notebook      # launch in browser
```
> Ideal for interactive coding, data exploration, and visualization.

### 3. Install Visual Studio Code
- Download from [code.visualstudio.com](https://code.visualstudio.com)
- Install the **Python extension** (syntax highlighting, autocomplete, debugging)
- Set the **Python interpreter** to your installed Python version

---

## 📝 Basic Python Syntax

### Comments
```python
# Single-line comment

"""
Multi-line
comment
"""
```

### Indentation
Python uses **indentation** (not curly braces `{}`) to define code blocks.

---


### Data Types at a Glance

| Type | Example | Mutable? |
|------|---------|----------|
| `int` | `25`, `-3` | — |
| `float` | `3.14`, `-1.5` | — |
| `str` | `"Alice"` | No |
| `list` | `[1, 2, 3]` | ✅ Yes |
| `tuple` | `(10, 20)` | ❌ No |
| `dict` | `{"key": "value"}` | ✅ Yes |
| `bool` | `True`, `False` | — |

---
