import random


def roll_dice_simulation(num_rolls):
    """Simulates rolling two dice a specified number of times."""

    sums_count = {i: 0 for i in range(2, 13)}
    for _ in range(num_rolls):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        roll_sum = die1 + die2
        sums_count[roll_sum] += 1
    return sums_count


def calculate_probabilities(sums_count, num_rolls):
    """Calculates the probabilities in percents of each sum from the simulation"""
    probabilities = {sum_val: (count / num_rolls) *
                     100 for sum_val, count in sums_count.items()}
    return probabilities


if __name__ == "__main__":

    number_of_rolls = 10000000

    simulation_results = roll_dice_simulation(number_of_rolls)

    simulated_probabilities = calculate_probabilities(
        simulation_results, number_of_rolls)

    theoretical_probabilities = {
        2: 2.78, 3: 5.56, 4: 8.33, 5: 11.11, 6: 13.89, 7: 16.67,
        8: 13.89, 9: 11.11, 10: 8.33, 11: 5.56, 12: 2.78
    }

    print("-" * 100)
    print(f"{'Сума':10} | {'Теоретична ймовірність (%)':30} | {'Симуляційна ймовірність (%)':30}")
    print("-" * 100)

    for sum_value in sorted(simulated_probabilities.keys()):
        theoretical = theoretical_probabilities[sum_value]
        simulated = simulated_probabilities[sum_value]
        print(f"{sum_value:<10} | {theoretical:<30.2f} | {simulated:<30.2f}")
