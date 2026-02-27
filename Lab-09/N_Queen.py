import random

class NQueenHillClimbing:

    def __init__(self, n):
        self.n = n
        self.board = [random.randint(0, n - 1) for _ in range(n)]

    def calculate_conflicts(self, board):
        conflicts = 0
        for i in range(self.n):
            for j in range(i + 1, self.n):
                if board[i] == board[j]:
                    conflicts += 1
                elif abs(board[i] - board[j]) == abs(i - j):
                    conflicts += 1
        return conflicts

    def get_best_neighbor(self):
        best_board = self.board[:]
        min_conflicts = self.calculate_conflicts(self.board)

        for col in range(self.n):
            original_row = self.board[col]

            for row in range(self.n):
                if row != original_row:
                    self.board[col] = row
                    conflicts = self.calculate_conflicts(self.board)

                    if conflicts < min_conflicts:
                        min_conflicts = conflicts
                        best_board = self.board[:]

            self.board[col] = original_row

        return best_board, min_conflicts

    def solve(self, max_steps=1000):
        for _ in range(max_steps):
            current_conflicts = self.calculate_conflicts(self.board)

            if current_conflicts == 0:
                return self.board

            best_neighbor, min_conflicts = self.get_best_neighbor()

            if min_conflicts >= current_conflicts:
                return None  # Stuck

            self.board = best_neighbor

        return None


# 🔁 RANDOM RESTART DRIVER
n = int(input("Enter value of N: "))

if n < 4:
    print("Solution does not exist for N < 4")
else:
    attempts = 0
    while True:
        attempts += 1
        solver = NQueenHillClimbing(n)
        solution = solver.solve()

        if solution:
            print("\nSolution Found after", attempts, "restart(s):")
            print(solution)

            print("\nBoard Representation:")
            for row in solution:
                line = ["Q" if i == row else "." for i in range(n)]
                print(" ".join(line))
            break
