import pandas as pd
import matplotlib.pyplot as plt
import os


class DataAnalysisApp:
    def __init__(self):
        self.df = None


    def load_dataset(self):
        print("\n== Load Dataset ==")
        path = input("Enter the path of the dataset (CSV file): ").strip()
        try:
            self.df = pd.read_csv(path)
            print("Dataset loaded successfully!")
        except FileNotFoundError:
            print(f"Error: File '{path}' not found.")
        except Exception as e:
            print(f"Error loading dataset: {e}")


    def explore_data(self):
        if self.df is None:
            print("\nNo dataset loaded. Please load a dataset first.")
            return

        print("\n== Explore Data ==")
        print("1. Display the first 5 rows")
        print("2. Display the last 5 rows")
        print("3. Display column names")
        print("4. Display data types")
        print("5. Display basic info")
        choice = input("Enter your choice: ").strip()

        print()
        if choice == "1":
            print(self.df.head())
        elif choice == "2":
            print(self.df.tail())
        elif choice == "3":
            print(self.df.columns.tolist())
        elif choice == "4":
            print(self.df.dtypes)
        elif choice == "5":
            print(self.df.info())
        else:
            print("Invalid choice.")

    # ------------------------------------------------------------------
    # 3. Perform DataFrame Operations
    # ------------------------------------------------------------------
    def dataframe_operations(self):
        if self.df is None:
            print("\nNo dataset loaded. Please load a dataset first.")
            return

        print("\n== Perform DataFrame Operations ==")
        print("1. Filter rows by column value")
        print("2. Sort by column")
        print("3. Select specific columns")
        print("4. Rename a column")
        print("5. Drop a column")
        print("6. Group by column and aggregate")
        choice = input("Enter your choice: ").strip()

        print()
        try:
            if choice == "1":
                col = input("Enter column name to filter on: ").strip()
                val = input(f"Enter value for '{col}': ").strip()
                # Try to match numeric values too
                try:
                    val_cast = self.df[col].dtype.type(val)
                except Exception:
                    val_cast = val
                result = self.df[self.df[col] == val_cast]
                print(result)
            elif choice == "2":
                col = input("Enter column name to sort by: ").strip()
                order = input("Ascending order? (y/n): ").strip().lower()
                result = self.df.sort_values(by=col, ascending=(order != "n"))
                print(result)
            elif choice == "3":
                cols = input("Enter column names separated by commas: ").strip()
                cols = [c.strip() for c in cols.split(",")]
                print(self.df[cols])
            elif choice == "4":
                old_name = input("Enter current column name: ").strip()
                new_name = input("Enter new column name: ").strip()
                self.df.rename(columns={old_name: new_name}, inplace=True)
                print(f"Column '{old_name}' renamed to '{new_name}'.")
            elif choice == "5":
                col = input("Enter column name to drop: ").strip()
                self.df.drop(columns=[col], inplace=True)
                print(f"Column '{col}' dropped.")
            elif choice == "6":
                group_col = input("Enter column name to group by: ").strip()
                agg_col = input("Enter column name to aggregate: ").strip()
                agg_func = input("Enter aggregation function (sum/mean/count/min/max): ").strip()
                result = self.df.groupby(group_col)[agg_col].agg(agg_func)
                print(result)
            else:
                print("Invalid choice.")
        except KeyError as e:
            print(f"Error: Column {e} not found in dataset.")
        except Exception as e:
            print(f"Error performing operation: {e}")

    def handle_missing_data(self):
        if self.df is None:
            print("\nNo dataset loaded. Please load a dataset first.")
            return

        print("\n== Handle Missing Data ==")
        print("1. Display rows with missing values")
        print("2. Fill missing values with mean")
        print("3. Drop rows with missing values")
        print("4. Replace missing values with a specific value")
        choice = input("Enter your choice: ").strip()

        print()
        missing_count = self.df.isnull().sum().sum()

        if choice == "1":
            if missing_count == 0:
                print("No missing values found in the dataset!")
            else:
                print(self.df[self.df.isnull().any(axis=1)])
        elif choice == "2":
            if missing_count == 0:
                print("No missing values found in the dataset!")
            else:
                numeric_cols = self.df.select_dtypes(include="number").columns
                self.df[numeric_cols] = self.df[numeric_cols].fillna(
                    self.df[numeric_cols].mean()
                )
                print("Missing values filled with column mean (numeric columns only).")
        elif choice == "3":
            if missing_count == 0:
                print("No missing values found in the dataset!")
            else:
                before = len(self.df)
                self.df.dropna(inplace=True)
                after = len(self.df)
                print(f"Dropped {before - after} rows with missing values.")
        elif choice == "4":
            if missing_count == 0:
                print("No missing values found in the dataset!")
            else:
                value = input("Enter the value to replace missing data with: ").strip()
                self.df.fillna(value, inplace=True)
                print(f"Missing values replaced with '{value}'.")
        else:
            print("Invalid choice.")

    def descriptive_statistics(self):
        if self.df is None:
            print("\nNo dataset loaded. Please load a dataset first.")
            return

        print("\n== Generate Descriptive Statistics ==")
        print("1. Summary statistics (describe)")
        print("2. Mean of numeric columns")
        print("3. Median of numeric columns")
        print("4. Standard deviation of numeric columns")
        print("5. Correlation matrix")
        choice = input("Enter your choice: ").strip()

        print()
        numeric_df = self.df.select_dtypes(include="number")
        if choice == "1":
            print(self.df.describe())
        elif choice == "2":
            print(numeric_df.mean())
        elif choice == "3":
            print(numeric_df.median())
        elif choice == "4":
            print(numeric_df.std())
        elif choice == "5":
            print(numeric_df.corr())
        else:
            print("Invalid choice.")

    def data_visualization(self):
        if self.df is None:
            print("\nNo dataset loaded. Please load a dataset first.")
            return

        print("\n== Data Visualization ==")
        print("1. Bar Plot")
        print("2. Line Plot")
        print("3. Scatter Plot")
        print("4. Pie Chart")
        print("5. Histogram")
        print("6. Stack Plot")
        choice = input("Enter your choice: ").strip()

        print()
        try:
            plt.figure(figsize=(8, 6))

            if choice == "1":
                x_col = input("Enter x-axis column name: ").strip()
                y_col = input("Enter y-axis column name: ").strip()
                self.df.plot(kind="bar", x=x_col, y=y_col, legend=False)
                plt.title(f"Bar Plot: {y_col} vs {x_col}")
                print("Generating bar plot...")
                print("Bar plot displayed successfully!")

            elif choice == "2":
                x_col = input("Enter x-axis column name: ").strip()
                y_col = input("Enter y-axis column name: ").strip()
                self.df.plot(kind="line", x=x_col, y=y_col, legend=False)
                plt.title(f"Line Plot: {y_col} vs {x_col}")
                print("Generating line plot...")
                print("Line plot displayed successfully!")

            elif choice == "3":
                x_col = input("Enter x-axis column name: ").strip()
                y_col = input("Enter y-axis column name: ").strip()
                plt.scatter(self.df[x_col], self.df[y_col])
                plt.xlabel(x_col)
                plt.ylabel(y_col)
                plt.title(f"Scatter Plot: {y_col} vs {x_col}")
                print("Generating scatter plot...")
                print("Scatter plot displayed successfully!")

            elif choice == "4":
                col = input("Enter column name for pie chart (categorical): ").strip()
                value_col = input("Enter column name for values: ").strip()
                grouped = self.df.groupby(col)[value_col].sum()
                grouped.plot(kind="pie", autopct="%1.1f%%")
                plt.ylabel("")
                plt.title(f"Pie Chart: {value_col} by {col}")
                print("Generating pie chart...")
                print("Pie chart displayed successfully!")

            elif choice == "5":
                col = input("Enter column name for histogram: ").strip()
                self.df[col].plot(kind="hist", bins=10)
                plt.xlabel(col)
                plt.title(f"Histogram of {col}")
                print("Generating histogram...")
                print("Histogram displayed successfully!")

            elif choice == "6":
                x_col = input("Enter x-axis column name: ").strip()
                y_cols = input("Enter y-axis column names separated by commas: ").strip()
                y_cols = [c.strip() for c in y_cols.split(",")]
                plt.stackplot(self.df[x_col], *[self.df[c] for c in y_cols], labels=y_cols)
                plt.xlabel(x_col)
                plt.legend(loc="upper left")
                plt.title("Stack Plot")
                print("Generating stack plot...")
                print("Stack plot displayed successfully!")

            else:
                print("Invalid choice.")
                plt.close()
                return

            plt.tight_layout()
            plt.show()

        except KeyError as e:
            print(f"Error: Column {e} not found in dataset.")
            plt.close()
        except Exception as e:
            print(f"Error generating plot: {e}")
            plt.close()

    # ------------------------------------------------------------------
    # 7. Save Visualization
    # ------------------------------------------------------------------
    def save_visualization(self):
        print("\n== Save Visualization ==")
        filename = input("Enter file name to save the plot (e.g., scatter_plot.png): ").strip()
        try:
            if plt.get_fignums():
                plt.savefig(filename)
                print(f"Visualization saved as {filename} successfully!")
            else:
                print("No active plot found. Generate a visualization first (option 6).")
        except Exception as e:
            print(f"Error saving visualization: {e}")

    def display_menu(self):
        print("\n========== Data Analysis & Visualization Program ==========")
        print("Please select an option:")
        print("1. Load Dataset")
        print("2. Explore Data")
        print("3. Perform DataFrame Operations")
        print("4. Handle Missing Data")
        print("5. Generate Descriptive Statistics")
        print("6. Data Visualization")
        print("7. Save Visualization")
        print("8. Exit")
        print("=============================================================")

    def run(self):
        while True:
            self.display_menu()
            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                self.load_dataset()
            elif choice == "2":
                self.explore_data()
            elif choice == "3":
                self.dataframe_operations()
            elif choice == "4":
                self.handle_missing_data()
            elif choice == "5":
                self.descriptive_statistics()
            elif choice == "6":
                self.data_visualization()
            elif choice == "7":
                self.save_visualization()
            elif choice == "8":
                print("\nExiting the program. Goodbye!")
                break
            else:
                print("\nInvalid choice. Please select a valid option (1-8).")


if __name__ == "__main__":
    app = DataAnalysisApp()
    app.run()
