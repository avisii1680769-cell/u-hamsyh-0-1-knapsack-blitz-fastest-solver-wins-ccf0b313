"""Exact batch knapsack solver for the Linux Python 3.13 file harness."""

import sys


def solve(items, capacity, total_weight, total_value):
    n = len(items)
    if total_weight <= capacity:
        return total_value

    capacity_cost = n * capacity
    value_cost = n * total_value
    mitm_cost = (1 << ((n + 1) // 2)) * ((n + 1) // 2 + 2) if n <= 30 else 10**30
    if capacity_cost <= 2000000 and capacity_cost <= value_cost and capacity_cost <= mitm_cost:
        dp = [0] * (capacity + 1)
        for weight, value in items:
            for room in range(capacity, weight - 1, -1):
                candidate = dp[room - weight] + value
                if candidate > dp[room]:
                    dp[room] = candidate
        return dp[capacity]

    if value_cost <= 2000000 and value_cost <= mitm_cost:
        dp = [capacity + 1] * (total_value + 1)
        dp[0] = 0
        reached = 0
        for weight, value in items:
            reached += value
            for score in range(reached, value - 1, -1):
                candidate = dp[score - value] + weight
                if candidate < dp[score]:
                    dp[score] = candidate
        for score in range(total_value, -1, -1):
            if dp[score] <= capacity:
                return score

    # Enumerate each half once; discard overweight subsets immediately.
    middle = n // 2
    left = [(0, 0)]
    right = [(0, 0)]
    for weight, value in items[:middle]:
        left += [(w + weight, v + value) for w, v in left if w + weight <= capacity]
    for weight, value in items[middle:]:
        right += [(w + weight, v + value) for w, v in right if w + weight <= capacity]
    right.sort()
    weights = []
    values = []
    best = -1
    for weight, value in right:
        if value > best:
            # Equal weights keep only their largest value in the frontier.
            if weights and weight == weights[-1]:
                values[-1] = value
            else:
                weights.append(weight)
                values.append(value)
            best = value
    size = len(weights)
    answer = 0
    for weight, value in left:
        room = capacity - weight
        low = 0
        high = size
        while low < high:
            mid = (low + high) // 2
            if weights[mid] <= room:
                low = mid + 1
            else:
                high = mid
        candidate = value + values[low - 1]
        if candidate > answer:
            answer = candidate
    return answer


def main():
    # posix is already loaded by Python on the Linux judge: no extra imports.
    for name in sys.modules['posix'].listdir('/input'):
        if not name.endswith('.in'):
            continue
        with open('/input/' + name, 'rb') as source:
            tokens = iter(source.read().split())
        integer = int
        take = tokens.__next__
        answers = []
        for _ in range(integer(take())):
            count = integer(take())
            capacity = integer(take())
            items = []
            append = items.append
            total_weight = total_value = 0
            for _ in range(count):
                weight = integer(take())
                value = integer(take())
                if weight <= capacity and value:
                    append((weight, value))
                    total_weight += weight
                    total_value += value
            answers.append(str(solve(items, capacity, total_weight, total_value)))
        with open('/output/' + name[:-3] + '.out', 'w') as target:
            target.write('\n'.join(answers) + '\n')


if __name__ == '__main__':
    main()
