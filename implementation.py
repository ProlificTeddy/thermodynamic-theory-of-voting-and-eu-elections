import numpy as np
import matplotlib.pyplot as plt
import torch

def rayleigh_jeans_distribution(energies, temperature):
    """
    Compute the Rayleigh-Jeans distribution for a given set of energies and temperature.
    """
    return 1 / (energies * temperature)

def normalize_distribution(distribution):
    """
    Normalize a distribution to ensure the sum equals 1.
    """
    return distribution / np.sum(distribution)

def generate_vote_distribution(num_parties, temperature):
    """
    Generate a synthetic vote distribution based on the Rayleigh-Jeans distribution.
    """
    # Generate random energy levels for the parties
    energies = np.random.uniform(0.1, 10, size=num_parties)  # Avoid zero to prevent division by zero
    # Compute the Rayleigh-Jeans distribution
    distribution = rayleigh_jeans_distribution(energies, temperature)
    # Normalize the distribution to represent vote fractions
    vote_distribution = normalize_distribution(distribution)
    return vote_distribution

def lorenz_curve(vote_distribution):
    """
    Compute the Lorenz curve for a given vote distribution.
    """
    sorted_votes = np.sort(vote_distribution)
    cumulative_votes = np.cumsum(sorted_votes)
    cumulative_votes = np.insert(cumulative_votes, 0, 0)  # Add a zero at the start
    return cumulative_votes / cumulative_votes[-1]

def gini_coefficient(vote_distribution):
    """
    Compute the Gini coefficient for a given vote distribution.
    """
    lorenz = lorenz_curve(vote_distribution)
    n = len(vote_distribution)
    return 1 - 2 * np.sum(lorenz[:-1]) / n

if __name__ == '__main__':
    # Number of parties
    num_parties = 10
    # Temperature parameter (controls dispersion)
    temperature = 1.0

    # Generate a synthetic vote distribution
    vote_distribution = generate_vote_distribution(num_parties, temperature)

    # Compute the Lorenz curve
    lorenz = lorenz_curve(vote_distribution)

    # Compute the Gini coefficient
    gini = gini_coefficient(vote_distribution)

    # Display results
    print("Vote Distribution:", vote_distribution)
    print("Gini Coefficient:", gini)

    # Plot the Lorenz curve
    plt.figure(figsize=(8, 6))
    plt.plot(np.linspace(0, 1, len(lorenz)), lorenz, label="Lorenz Curve")
    plt.plot([0, 1], [0, 1], linestyle='--', color='gray', label="Equality Line")
    plt.title("Lorenz Curve of Vote Distribution")
    plt.xlabel("Cumulative Share of Parties")
    plt.ylabel("Cumulative Share of Votes")
    plt.legend()
    plt.grid()
    plt.show()