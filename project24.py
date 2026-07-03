###    NumPy Statistics Dashboard (CLI) — 
# Takes a dataset as input, computes mean, 
# median, std deviation, min/max using NumPy; displays a simple text-based summary report
import numpy as np

class StatisticsDashboard:

    def __init__(self):
        self.data = []

    def get_data(self):
        numbers = input(
            "Enter numbers separated by spaces: "
        )

        self.data = np.array(
            [float(num) for num in numbers.split()]
        )

    def generate_report(self):

        if len(self.data) == 0:
            print("No data available.")
            return

        print("\n===== STATISTICS REPORT =====")

        print("Dataset          :", self.data)

        print("Count            :", len(self.data))

        print("Mean             :", np.mean(self.data))

        print("Median           :", np.median(self.data))

        print("Standard Deviation:",
              np.std(self.data))

        print("Minimum Value    :", np.min(self.data))

        print("Maximum Value    :", np.max(self.data))

        print("Sum              :", np.sum(self.data))


dashboard = StatisticsDashboard()

dashboard.get_data()

dashboard.generate_report()