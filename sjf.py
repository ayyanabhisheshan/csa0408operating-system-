def sjf_scheduling(processes, burst_time):
    n = len(processes)
    waiting_time = [0] * n
    turnaround_time = [0] * n

    # Sort processes by burst time (Shortest Job First)
    sorted_processes = sorted(zip(processes, burst_time), key=lambda x: x[1])

    # Reassign after sorting
    processes, burst_time = zip(*sorted_processes)

    # Waiting time for first process = 0
    waiting_time = [0] * n
    for i in range(1, n):
        waiting_time[i] = waiting_time[i - 1] + burst_time[i - 1]

    # Turnaround time = Burst + Waiting
    turnaround_time = [burst_time[i] + waiting_time[i] for i in range(n)]

    # Calculate averages
    avg_wt = sum(waiting_time) / n
    avg_tat = sum(turnaround_time) / n

    # Print table
    print("\nProcess\tBurst Time\tWaiting Time\tTurnaround Time")
    for i in range(n):
        print(f"P{processes[i]}\t{burst_time[i]}\t\t{waiting_time[i]}\t\t{turnaround_time[i]}")

    print(f"\nAverage Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")


# -------------------------------
# Example usage
# -------------------------------
if __name__ == "__main__":
    n = int(input("Enter the number of processes: "))
    processes = [i + 1 for i in range(n)]
    burst_time = []

    for i in range(n):
        bt = int(input(f"Enter Burst Time for Process P{i+1}: "))
        burst_time.append(bt)

    sjf_scheduling(processes, burst_time)
