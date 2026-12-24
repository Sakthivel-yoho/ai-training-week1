from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
df = pd.read_csv(folder / 'employees.csv')
averages = df.groupby('department')['salary'].mean()
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [12, 15, 14, 18, 22, 25]

def bar_chart(ax):
    bars = ax.bar(averages.index, averages.values)
    ax.bar_label(bars, fmt='%.2f', padding=3)
    ax.set_ylim(0, averages.max() * 1.18)
    ax.set(title='Average Salary per Department', xlabel='Department', ylabel='Average Salary (INR)')

def histogram(ax):
    ax.hist(df['salary'], bins=5, edgecolor='black')
    ax.set(title='Salary Distribution', xlabel='Salary (INR)', ylabel='Frequency')
    ax.set_yticks(range(0, 5))

def scatter_chart(ax):
    for department, group in df.groupby('department'):
        ax.scatter(group['id'], group['salary'], label=department, s=55)
    ax.set(title='Employee ID vs Salary', xlabel='Employee ID', ylabel='Salary (INR)')
    ax.set_xticks(df['id'])
    ax.legend()

def line_chart(ax):
    ax.plot(months, sales, marker='o', label='Sales')
    ax.set(title='Monthly Sales (Jan-Jun)', xlabel='Month', ylabel='Sales')
    ax.legend()
    ax.grid(alpha=0.3)

charts = [(bar_chart, 'average_salary.png'), (histogram, 'salary_histogram.png'),
          (scatter_chart, 'salary_scatter.png'), (line_chart, 'monthly_sales.png')]

for draw, filename in charts:
    fig, ax = plt.subplots(figsize=(8, 5))
    draw(ax)
    fig.tight_layout()
    fig.savefig(folder / filename, dpi=160)
    plt.close(fig)

fig, axes = plt.subplots(2, 2, figsize=(13, 9))
for ax, (draw, filename) in zip(axes.flat, charts):
    draw(ax)
fig.tight_layout()
fig.savefig(folder / 'bonus_combined_charts.png', dpi=160)
plt.close(fig)

print('Average salary per department:')
print(averages.to_string(float_format=lambda x: f'{x:.2f}'))
print('\nAll four charts and the bonus figure saved successfully.')
