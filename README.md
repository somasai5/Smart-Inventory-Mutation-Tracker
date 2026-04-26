# 📦 Smart Inventory Mutation Tracker

## 📘 Project Overview

This project demonstrates the difference between **Shallow Copy** and **Deep Copy** in Python using a real-world inventory system.

The inventory is modeled as a **list of dictionaries with nested fields**. By applying controlled mutation on copied data, we observe whether the **original data changes or remains unaffected**.

---

## 🎯 Objectives

* Understand shallow vs deep copy behavior
* Work with nested data structures
* Apply mutation logic on selected data
* Analyze differences using comparison

---

## 🧠 Key Concepts

### 🔴 Shallow Copy

* Copies only the outer structure
* Nested objects are **shared**
* Changes affect original data

### 🟢 Deep Copy

* Copies all nested objects
* Creates **independent data**
* Changes do NOT affect original

---

## ⚙️ Personalization Logic

* **Register Number:** 24110011658
* **Formula Used:**

  ```python
  index = (roll_number % 7) % length
  ```

👉 Only the selected index item is mutated.

---

## 🧪 Test Cases

**Test Case 1: Shallow Copy Behavior**

* Expected: Original data changes
* Result: Verified

**Test Case 2: Deep Copy Behavior**

* Expected: Original data unchanged
* Result: Verified

**Test Case 3: Personalization Logic**

* Expected: Only one item modified
* Result: Verified

---

## 🖥️ Sample Output

```text
Selected Index: 2

==================================================
ORIGINAL INVENTORY
==================================================
0. Wireless Headphones
   Price  : 3500
   Stock  : 18
   Rating : 4.6

1. Office Chair
   Price  : 7200
   Stock  : 8
   Rating : 4.2

2. Electric Kettle
   Price  : 1800
   Stock  : 30
   Rating : 3.9

3. Smart Watch
   Price  : 9500
   Stock  : 12
   Rating : 4.8

==================================================
TUPLE SUMMARY
==================================================
Shallow Copy → (1, 3)
Deep Copy → (1, 3)
```

---

## 🔍 Differences Observed

* **Shallow Copy:** Original data is affected due to shared nested references
* **Deep Copy:** Original data remains unchanged due to independent copies

---

## 🧾 Explanation

Shallow copy creates a new outer list but keeps references to the same inner dictionaries. Therefore, modifying nested data affects both original and copied structures.

Deep copy creates a completely independent copy of all nested elements, ensuring that changes in the copied data do not affect the original.

---

## 📚 Learning Outcomes

* Difference between shallow and deep copy
* Handling nested dictionaries
* Understanding reference vs independent memory
* Writing modular Python programs

---

## 📂 Project Structure

```
project/
│── main.py
│── README.md
```

---

## ✅ How to Run

```bash
python main.py
```

---

## ✍️ Author

**SomaSaish Kona**
Register Number: 24110011658

---

## 📌 Note

This project is created for academic purposes. All logic and implementation are original.
