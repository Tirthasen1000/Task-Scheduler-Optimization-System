# 🚀 Task Scheduler Optimization System

A Data Structures & Algorithms based scheduling system that optimizes task execution using **Greedy Algorithms**, **Priority Queues (Heap)**, and **Sorting Techniques** to maximize task completion and total profit while minimizing missed deadlines.

---

## 📌 Project Overview

In real-world systems, tasks compete for limited resources and time.

This project simulates how modern systems intelligently decide:

* Which task should execute first?
* Which tasks should be prioritized?
* How can deadlines be satisfied?
* How can overall profit and efficiency be maximized?

The system accepts tasks with:

* Priority
* Deadline
* Execution Time
* Profit / Importance Score

and generates an optimized execution schedule.

---

## 🎯 Problem Statement

Organizations, operating systems, and cloud platforms handle thousands of tasks every day.

Without optimization:

* High-priority tasks may be delayed
* Important deadlines may be missed
* Resources may be wasted
* Overall productivity decreases

This project solves that problem using scheduling optimization techniques inspired by real-world systems.

---

## 🏗️ System Workflow

```text
Task Input
     │
     ▼
Task Validation
     │
     ▼
Sorting Engine
     │
     ▼
Priority Queue (Heap)
     │
     ▼
Greedy Scheduling Algorithm
     │
     ▼
Optimized Task Order
     │
     ▼
Execution Timeline
     │
     ▼
Performance Report
```

---

## 🧠 DSA Concepts Used

### Data Structures

* List
* Priority Queue
* Heap
* Dictionary

### Algorithms

* Sorting
* Greedy Scheduling
* Deadline Scheduling
* Priority-Based Optimization

### Complexity

| Operation   | Complexity |
| ----------- | ---------- |
| Sorting     | O(n log n) |
| Heap Insert | O(log n)   |
| Heap Remove | O(log n)   |
| Scheduling  | O(n log n) |

---

## ⚡ Features

✅ Task Creation

✅ Task Validation

✅ Deadline-Based Scheduling

✅ Priority Queue (Heap)

✅ Greedy Optimization

✅ Missed Deadline Detection

✅ Profit Calculation

✅ Execution Timeline Generation

✅ CSV Report Generation

✅ Text Report Generation

✅ Streamlit Dashboard

✅ Command-Line Interface (CLI)

---

## 📂 Project Structure

```text
Task-Scheduler-Optimization-System/
│
├── data/
│   └── sample_tasks.csv
│
├── docs/
│
├── images/
│   ├── dashboard_home.png
│   ├── task_input.png
│   ├── optimized_schedule.png
│   ├── missed_tasks.png
│   ├── profit_result.png
│   ├── csv_report.png
│   ├── performance_summary.png
│   ├── terminal_output.png
│   └── folder_structure.png
│
├── outputs/
│   ├── performance_summary.txt
│   └── schedule_report.csv
│
├── src/
│   ├── __init__.py
│   ├── task.py
│   ├── scheduler.py
│   ├── validator.py
│   ├── timeline.py
│   └── report_generator.py
│
├── app.py
├── main.py
├── requirements.txt
└── README.md
```

---

## 🛠️ Technologies Used

| Technology | Purpose           |
| ---------- | ----------------- |
| Python     | Core Development  |
| Streamlit  | Dashboard         |
| Pandas     | Data Processing   |
| Heapq      | Priority Queue    |
| CSV        | Report Generation |

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/Task-Scheduler-Optimization-System.git
```

### Move Into Project

```bash
cd Task-Scheduler-Optimization-System
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run CLI Version

```bash
python main.py
```

---

## 🌐 Run Dashboard Version

```bash
streamlit run app.py
```

---

## 📊 Sample Input

| Task                    | Priority | Deadline | Time | Profit |
| ----------------------- | -------- | -------- | ---- | ------ |
| Project Proposal        | 10       | 2        | 1    | 150    |
| Database Design         | 9        | 3        | 2    | 120    |
| Backend API Development | 10       | 5        | 3    | 200    |
| Authentication Module   | 9        | 4        | 2    | 180    |
| Deployment Setup        | 8        | 7        | 2    | 170    |

---

## 📈 Sample Output

```text
Completed Tasks

1. Project Proposal
2. Authentication Module
3. Deployment Setup

Missed Tasks

1. Documentation

Total Profit: 500
```

---

# 📸 Project Screenshots

## Dashboard Home

![Dashboard Home](images/dashboard_home.png)

---

## Task Input

![Task Input](images/task_input.png)

---

## Optimized Schedule

![Optimized Schedule](images/optimized_schedule.png)

---

## Missed Tasks

![Missed Tasks](images/missed_tasks.png)

---

## Profit Result

![Profit Result](images/profit_result.png)

---

## CSV Report

![CSV Report](images/csv_report.png)

---

## Performance Summary

![Performance Summary](images/performance_summary.png)

---

## Terminal Output

![Terminal Output](images/terminal_output.png)

---

## Folder Structure

![Folder Structure](images/folder_structure.png)

---

## 📄 Generated Reports

The project automatically generates:

### CSV Report

```text
outputs/schedule_report.csv
```

### Performance Summary

```text
outputs/performance_summary.txt
```

These reports can be used for:

* Performance Analysis
* Scheduling Evaluation
* Project Documentation

---

## 🌍 Real-World Applications

### Operating Systems

CPU Scheduling

### Cloud Computing

Job Scheduling

### Project Management

Task Prioritization

### Software Development

Sprint Planning

### Resource Management

Workload Optimization

---

## 🎓 Learning Outcomes

Through this project, I learned:

* Heap Data Structure
* Priority Queues
* Greedy Algorithms
* Scheduling Optimization
* Time Complexity Analysis
* Dashboard Development
* Report Generation
* Software Project Architecture
* GitHub Documentation

---

## 🔮 Future Improvements

* Gantt Chart Visualization
* CSV Upload Support
* Multi-User Scheduling
* Dynamic Programming Optimization
* Database Integration
* REST API Support
* Authentication System

---

## 💼 Interview Highlights

This project demonstrates:

* Data Structures & Algorithms
* Problem Solving
* Scheduling Optimization
* Python Development
* Software Engineering Principles
* Backend Logic Design

---

## 👨‍💻 Author

**Tirtha Sen**

Passionate about:

* Data Structures & Algorithms
* Software Development
* Backend Engineering
* System Design
* Problem Solving

---

⭐ If you found this project useful, consider giving it a star on GitHub.
