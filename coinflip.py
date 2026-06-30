import random

def flip_the_coin():
    return random.randint(0, 1)

def simulate():
    current_streak = 0
    resets = 0
    total_flips = 0
    current_streak_symbol = None

    while current_streak < 11:
        result = flip_the_coin()
        total_flips += 1

        if current_streak == 0:
            current_streak_symbol = result
            current_streak += 1
        else:
            if result == current_streak_symbol:
                current_streak += 1
            else:
                resets += 1
                current_streak = 0

    return total_flips, resets

simulations = 10000
min_flips, min_resets = simulate()
max_flips, max_resets = min_flips, min_resets
total_lost = (min_flips - 11 - min_resets) * 500

for i in range(1, simulations):
    total_flips, resets = simulate()
    total_lost += (total_flips - 11 - resets) * 500

    if total_flips < min_flips:
        min_flips = total_flips
        min_resets = resets
    if total_flips > max_flips:
        max_flips = total_flips
        max_resets = resets

    if i % 1000 == 0:
        print(f"Progress: {i} / {simulations}")

average_loss = total_lost / simulations

print(f"\nSimulations: {simulations}")
print(f"Average loss: {average_loss:,.0f}$ before winning a million dollars")
print(f"Fastest completion: {min_flips} flips, which would have meant a loss of {(min_flips - 11 - min_resets) * 500:,.0f}$ before winning a million dollars")
print(f"Slowest completion: {max_flips} flips, which would have meant a loss of {(max_flips - 11 - max_resets) * 500:,.0f}$ before winning a million dollars")