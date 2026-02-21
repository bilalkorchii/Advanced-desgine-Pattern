import matplotlib.pyplot as plt
import os

def save_scree_plot(variance, output_dir):

    plt.figure()
    plt.plot(range(1, len(variance)+1), variance, marker='o')
    plt.title("Scree Plot")
    plt.xlabel("Principal Components")
    plt.ylabel("Explained Variance Ratio")
    plt.grid()
    plt.savefig(os.path.join(output_dir, "scree_plot.png"))
    plt.close()