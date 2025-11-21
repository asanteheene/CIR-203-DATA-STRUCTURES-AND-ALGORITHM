import numpy as np
transaction_volumes = np.array([
    [100, 200, 150, 1200, 3000, 1100],
    [90, 210, 160, 1150, 2900, 1050],
    [95, 205, 155, 1180, 2950, 1080],
    [85, 195, 145, 1120, 2850, 1020],
    [80, 190, 140, 1100, 2800, 1000]
])
print("Transaction Volumes (Rows: Days, Columns: Hours):\n", transaction_volumes, "\n")

total_per_branch = np.sum(transaction_volumes, axis=0)
print("Total transactions per branch (hourly):", total_per_branch, "\n")

highest_branch_index = np.argmax(total_per_branch)
print(f"Branch {highest_branch_index + 1} has the highest total transactions: {total_per_branch[highest_branch_index]}\n")

average_monthly = np.mean(transaction_volumes, axis=0)
print("Average monthly transaction volume across all branches:", average_monthly, "\n")

reshaped_volumes = transaction_volumes.reshape(3, 8)
print("Reshaped transaction volumes (3x8):\n", reshaped_volumes, "\n")

print("Implication: Reshaping changes the structure of the data without changing its values. In this context, the original meaning of rows as branches and columns as months is lost. The data is now grouped differently, so each row and column no longer represents a specific branch or month. Use reshaping only when you intend to process the data in a new structure, not when you need to preserve the original context.")