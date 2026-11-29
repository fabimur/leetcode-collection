class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        remaining = Counter(tasks)
        time = 0
        round_size  = n + 1

        while remaining:
            selected = remaining.most_common(round_size)
            for task, count in selected:
                if count == 1:
                    del remaining[task]
                else:
                    remaining[task] -= 1

            time += round_size if remaining else len(selected)

        return time