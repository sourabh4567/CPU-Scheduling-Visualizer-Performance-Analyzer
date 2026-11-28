import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from scheduler.algorithms import run_all, fcfs, sjf_non_preemptive, priority_non_preemptive, round_robin

st.set_page_config(page_title="CPU Scheduling Visualizer", page_icon="🖥️", layout="wide")
st.title("🖥️ CPU Scheduling Visualizer & Performance Analyzer")
st.caption("Explore CPU scheduling algorithms, Gantt charts, and performance metrics.")

if "processes" not in st.session_state:
    st.session_state.processes = pd.DataFrame([
        {"pid": "P1", "arrival": 0, "burst": 5, "priority": 2},
        {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1},
        {"pid": "P3", "arrival": 2, "burst": 8, "priority": 3},
        {"pid": "P4", "arrival": 3, "burst": 6, "priority": 2},
    ])

with st.sidebar:
    st.header("Simulation settings")
    quantum = st.number_input("Round Robin time quantum", min_value=1, max_value=100, value=2, step=1)
    st.info("Priority rule: a smaller number means a higher priority.")
    st.markdown("**Algorithms**\n- FCFS\n- SJF (non-preemptive)\n- Priority (non-preemptive)\n- Round Robin")

st.subheader("1. Enter process details")
st.write("Edit the table directly. Arrival time must be ≥ 0 and burst time must be > 0.")
edited = st.data_editor(
    st.session_state.processes,
    num_rows="dynamic",
    use_container_width=True,
    column_config={
        "pid": st.column_config.TextColumn("Process ID", required=True),
        "arrival": st.column_config.NumberColumn("Arrival Time", min_value=0, step=1, required=True),
        "burst": st.column_config.NumberColumn("Burst Time", min_value=1, step=1, required=True),
        "priority": st.column_config.NumberColumn("Priority (lower = higher)", step=1, required=True),
    },
    key="process_editor"
)
c1, c2 = st.columns([1, 5])
with c1:
    if st.button("Reset sample data"):
        st.session_state.processes = pd.DataFrame([
            {"pid": "P1", "arrival": 0, "burst": 5, "priority": 2},
            {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1},
            {"pid": "P3", "arrival": 2, "burst": 8, "priority": 3},
            {"pid": "P4", "arrival": 3, "burst": 6, "priority": 2},
        ])
        st.rerun()

if st.button("▶ Run scheduling simulation", type="primary"):
    try:
        records = edited.to_dict(orient="records")
        results = run_all(records, int(quantum))
        st.session_state.results = results
        st.session_state.last_processes = records
    except Exception as e:
        st.error(str(e))

if "results" in st.session_state:
    results = st.session_state.results
    st.divider()
    st.subheader("2. Performance comparison")
    comparison = []
    for r in results:
        comparison.append({"Algorithm": r["algorithm"], **r["averages"]})
    comp_df = pd.DataFrame(comparison)
    st.dataframe(comp_df.round(3), use_container_width=True, hide_index=True)

    best = min(results, key=lambda r: r["averages"]["Average Waiting Time"])
    st.success(f"Lowest average waiting time for this workload: **{best['algorithm']}** "
               f"({best['averages']['Average Waiting Time']:.2f} time units). "
               "This is a workload-specific result, not a universal ranking.")

    st.subheader("3. Gantt charts")
    tabs = st.tabs([r["algorithm"] for r in results])
    for tab, result in zip(tabs, results):
        with tab:
            segments = result["segments"]
            fig, ax = plt.subplots(figsize=(12, 2.4))
            labels = sorted({s["pid"] for s in segments if s["pid"] != "IDLE"})
            palette = plt.get_cmap("tab20")
            color_map = {pid: palette(i % 20) for i, pid in enumerate(labels)}
            for s in segments:
                width = s["end"] - s["start"]
                color = "#dddddd" if s["pid"] == "IDLE" else color_map[s["pid"]]
                ax.barh(0, width, left=s["start"], height=0.55, color=color, edgecolor="black")
                ax.text(s["start"] + width/2, 0, s["pid"], ha="center", va="center", fontsize=9)
                ax.text(s["start"], -0.43, str(s["start"]), ha="center", va="top", fontsize=8)
            if segments:
                ax.text(segments[-1]["end"], -0.43, str(segments[-1]["end"]), ha="center", va="top", fontsize=8)
            ax.set_yticks([])
            ax.set_xlabel("Time")
            ax.set_title(result["algorithm"])
            ax.set_xlim(0, max(s["end"] for s in segments) + 1)
            ax.grid(axis="x", linestyle=":", alpha=0.5)
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

            st.markdown("**Execution segments**")
            st.dataframe(pd.DataFrame(segments), use_container_width=True, hide_index=True)
            st.markdown("**Per-process metrics**")
            st.dataframe(pd.DataFrame(result["metrics"]), use_container_width=True, hide_index=True)

    st.subheader("4. Metric interpretation")
    st.markdown("""
    - **Completion Time (CT):** time at which a process finishes.
    - **Turnaround Time (TAT):** `CT − Arrival Time`.
    - **Waiting Time (WT):** `TAT − Burst Time`.
    - **Response Time (RT):** `First CPU Start − Arrival Time`.
    - **Throughput:** completed processes per unit of elapsed time.
    - **CPU Utilization:** percentage of elapsed time spent executing processes (idle time excluded).
    """)
    csv = comp_df.to_csv(index=False).encode("utf-8")
    st.download_button("Download comparison as CSV", csv, "scheduling_comparison.csv", "text/csv")
else:
    st.info("Enter processes and click **Run scheduling simulation** to view results.")

with st.expander("Algorithm notes"):
    st.markdown("""
    **FCFS:** Executes ready processes in order of arrival. It is non-preemptive.

    **SJF:** Selects the available process with the smallest burst time. This implementation is non-preemptive.

    **Priority:** Selects the available process with the highest priority. Here, the smallest priority number is highest. This implementation is non-preemptive.

    **Round Robin:** Gives each ready process up to a fixed time quantum. Unfinished processes return to the end of the ready queue.
    """)
