# plot.py
import matplotlib.pyplot as plt

def create_cricket_plot():
    # Cricket score data
    players = ["Rohit", "Gill", "SKY","Samson"]
    runs = [45, 72, 35,111]

    # Create the plot
    plt.figure(figsize=(7, 4))
    plt.bar(players, runs)
    plt.title("Players Score Chart")
    plt.xlabel("Players score")
    plt.ylabel("Runs")
    plt.grid(axis='y', linestyle='--', alpha=0.5)

    # Save the plot
    plt.savefig("score_plot.png")
    plt.close()

# Run when executed directly
if __name__ == "__main__":
    create_cricket_plot()
    print("Plot saved as score_plot.png")
