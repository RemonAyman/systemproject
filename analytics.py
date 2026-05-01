import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

def plot_comparison(results_list, output_dir="results"):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    df = pd.DataFrame(results_list)
    
    # 1. Waiting Time Comparison
    plt.figure(figsize=(10, 6))
    sns.barplot(x="strategy", y="avg_wait", hue="strategy", data=df, palette="viridis", legend=False)
    plt.title("Average Waiting Time by Strategy")
    plt.ylabel("Avg Wait Time (minutes)")
    plt.savefig(f"{output_dir}/wait_time_comparison.png")
    plt.close()

    # 2. Critical Waiting Time Comparison
    plt.figure(figsize=(10, 6))
    sns.barplot(x="strategy", y="avg_critical_wait", hue="strategy", data=df, palette="magma", legend=False)
    plt.title("Average Waiting Time for Critical Patients")
    plt.ylabel("Avg Critical Wait Time (minutes)")
    plt.savefig(f"{output_dir}/critical_wait_comparison.png")
    plt.close()

    # 3. Utilization vs Strategy
    plt.figure(figsize=(10, 6))
    sns.barplot(x="strategy", y="utilization", hue="strategy", data=df, palette="coolwarm", legend=False)
    plt.title("Doctor Utilization by Strategy")
    plt.ylabel("Utilization %")
    plt.ylim(0, 1.1)
    plt.savefig(f"{output_dir}/utilization_comparison.png")
    plt.close()
    
    # 4. Scaling analysis (requires multiple runs with different patient counts)
    # This will be handled in the experiment runner
    
def plot_scaling(scaling_results, output_dir="results"):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    df = pd.DataFrame(scaling_results)
    
    plt.figure(figsize=(12, 7))
    sns.lineplot(x="num_patients", y="avg_wait", hue="strategy", marker="o", data=df)
    plt.title("Waiting Time vs System Scale")
    plt.xlabel("Number of Patients")
    plt.ylabel("Avg Waiting Time")
    plt.xscale('log')
    plt.grid(True)
    plt.savefig(f"{output_dir}/scaling_analysis.png")
    plt.close()

def get_summary_report(results_list):
    report = "### Simulation Summary\n\n"
    report += "| Strategy | Avg Wait | Critical Wait | Max Queue | Utilization | Throughput |\n"
    report += "|----------|----------|---------------|-----------|-------------|------------|\n"
    for r in results_list:
        report += f"| {r['strategy']} | {r['avg_wait']:.2f} | {r['avg_critical_wait']:.2f} | {r['max_queue']} | {r['utilization']:.2%} | {r['throughput']:.3f} |\n"
    return report
