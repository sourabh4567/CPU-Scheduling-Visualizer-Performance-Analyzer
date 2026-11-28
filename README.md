# CPU Scheduling Visualizer & Performance Analyzer

An interactive Operating Systems capstone project built to run on **Ubuntu Linux**. It simulates four CPU scheduling algorithms and compares their performance using Gantt charts and scheduling metrics.

## Features
- FCFS (First Come First Served)
- SJF (Shortest Job First, non-preemptive)
- Priority Scheduling (non-preemptive; smaller number = higher priority)
- Round Robin (user-configurable time quantum)
- Editable process input table
- Gantt charts and execution segment tables
- Completion, turnaround, waiting, and response time per process
- Average waiting, turnaround, and response times
- Throughput and CPU utilization
- CSV export of algorithm comparison
- Input validation and automated unit tests

## 1. Ubuntu prerequisites

Open the Ubuntu Terminal and install Python, pip, and virtual-environment support:

```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv
```

Check the installed version:

```bash
python3 --version
```

Python 3.9 or newer is recommended.

## 2. Open the project directory

If you extracted the ZIP into your Home directory:

```bash
cd ~/CPU_Scheduling_Visualizer
```

If it is in another location, use `cd` with that folder's actual path.

## 3. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

When activated, your terminal prompt normally shows `(.venv)`.

## 4. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 5. Run the application

```bash
streamlit run app.py
```

Streamlit normally opens the app in your browser at:

```text
http://localhost:8501
```

If the browser does not open automatically, copy that address into Firefox or another browser.

## 6. Run automated tests

Keep the virtual environment activated and run:

```bash
python -m unittest discover -s tests -v
```

## 7. Stop the application and leave the environment

Press `Ctrl + C` in the terminal running Streamlit. Then run:

```bash
deactivate
```

## Input format
Each process has:
- **Process ID:** unique text label
- **Arrival Time:** non-negative integer
- **Burst Time:** positive integer
- **Priority:** integer; smaller value means higher priority

The Round Robin time quantum must be a positive integer.

## Metric formulas
- Turnaround Time = Completion Time − Arrival Time
- Waiting Time = Turnaround Time − Burst Time
- Response Time = First CPU Start Time − Arrival Time
- Throughput = Number of completed processes / total elapsed simulation time
- CPU Utilization = (Busy CPU time / total elapsed simulation time) × 100

## Algorithm assumptions
1. FCFS uses arrival order; ties are broken by Process ID.
2. SJF is non-preemptive and chooses the shortest burst among processes that have arrived.
3. Priority is non-preemptive; lower numeric priority is higher priority.
4. Round Robin is preemptive and adds newly arrived processes to the ready queue before re-queuing the process whose time slice just ended.
5. Context-switch overhead is not modelled.
6. All times are integer time units.

## Project structure

```text
CPU_Scheduling_Visualizer/
├── app.py
├── requirements.txt
├── run.sh
├── README.md
├── .gitignore
├── scheduler/
│   ├── __init__.py
│   └── algorithms.py
├── tests/
│   └── test_algorithms.py
└── docs/
    └── project_report.md
```

## Suggested viva demonstration
1. Run the sample workload.
2. Compare the Gantt charts for all four algorithms.
3. Change the Round Robin quantum and observe how the execution sequence changes.
4. Change arrival times to create CPU idle time.
5. Explain why the best average waiting time can vary with the workload.
6. Run the unit tests and explain the invalid-input checks.
