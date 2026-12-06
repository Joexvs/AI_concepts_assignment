import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

np.random.seed(42)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = np.array([120, 150, 170, 140, 200, 230])


# 1. Line chart
plt.figure("Line Chart")
plt.plot(months, sales, marker="o", color="teal")
plt.title("Line Chart: Monthly Sales")
plt.xlabel("Month"); plt.ylabel("Sales"); plt.grid(True)

# 2. Pie chart
plt.figure("Pie Chart")
plt.pie([40, 25, 20, 15], labels=["Rent", "Food", "Transport", "Other"],
        autopct="%1.1f%%", startangle=90)
plt.title("Pie Chart: Budget Split")

# 3. Scatter plot
plt.figure("Scatter Plot")
x = np.random.rand(50) * 10
y = 2 * x + np.random.randn(50) * 2
plt.scatter(x, y, color="purple")
plt.title("Scatter Plot: Study Hours vs Score")
plt.xlabel("Hours"); plt.ylabel("Score")

# 4. Histogram
plt.figure("Histogram")
data = np.random.normal(60, 10, 500)
plt.hist(data, bins=20, color="skyblue", edgecolor="black")
plt.title("Histogram: Exam Marks")
plt.xlabel("Marks"); plt.ylabel("Students")

# 5. Box plot
plt.figure("Box Plot")
groups = [np.random.normal(m, 8, 100) for m in (50, 60, 70)]
plt.boxplot(groups)
plt.xticks([1, 2, 3], ["Class A", "Class B", "Class C"])
plt.title("Box Plot: Marks by Class")

# 6. Area chart
plt.figure("Area Chart")
plt.fill_between(months, sales, color="orange", alpha=0.5)
plt.plot(months, sales, color="darkorange")
plt.title("Area Chart: Monthly Sales")

# 7. Stacked bar chart
plt.figure("Stacked Bar Chart")
a = np.array([20, 35, 30, 35, 27])
b = np.array([25, 32, 34, 20, 25])
c = np.array([10, 12, 15, 18, 20])
yrs = ["2020", "2021", "2022", "2023", "2024"]
plt.bar(yrs, a, label="Phones")
plt.bar(yrs, b, bottom=a, label="Laptops")
plt.bar(yrs, c, bottom=a + b, label="Tablets")
plt.title("Stacked Bar Chart: Product Sales")
plt.legend()

# 8. Bubble chart
plt.figure("Bubble Chart")
x = np.random.rand(15) * 10
y = np.random.rand(15) * 10
size = np.random.rand(15) * 1000
plt.scatter(x, y, s=size, alpha=0.5, c=np.random.rand(15), cmap="viridis")
plt.title("Bubble Chart")
plt.xlabel("X"); plt.ylabel("Y")

# 9. Heatmap
plt.figure("Heatmap")
grid = np.random.rand(8, 8)
plt.imshow(grid, cmap="hot")
plt.colorbar(label="Intensity")
plt.title("Heatmap")

# 10. Radar chart
plt.figure("Radar Chart")
labels = ["Speed", "Power", "Skill", "Stamina", "Defense"]
vals = [4, 3, 5, 2, 4]
angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False)
vals_c = vals + vals[:1]
angles_c = np.append(angles, angles[0])
ax = plt.subplot(polar=True)
ax.plot(angles_c, vals_c, color="red")
ax.fill(angles_c, vals_c, color="red", alpha=0.25)
ax.set_xticks(angles)
ax.set_xticklabels(labels)
plt.title("Radar Chart: Player Stats")

# 11. Donut chart
plt.figure("Donut Chart")
plt.pie([45, 30, 25], labels=["A", "B", "C"], autopct="%1.0f%%",
        wedgeprops=dict(width=0.4))
plt.title("Donut Chart")

# 12. Waterfall chart
plt.figure("Waterfall Chart")
steps = ["Start", "Sales", "Refunds", "Costs", "Tax"]
changes = np.array([100, 60, -20, -35, -15])
cum = np.cumsum(changes)
bottoms = np.concatenate(([0], cum[:-1]))
colors = ["gray"] + ["green" if v > 0 else "red" for v in changes[1:]]
plt.bar(steps, changes, bottom=bottoms, color=colors)
plt.axhline(0, color="black", linewidth=0.8)
plt.title("Waterfall Chart: Profit Breakdown")

# 13. Treemap (drawn manually with rectangles, slice-and-dice)
plt.figure("Treemap")
ax = plt.gca()
sizes = np.array([50, 25, 15, 10])
names = ["Food", "Rent", "Transport", "Other"]
colors = ["#4c72b0", "#55a868", "#c44e52", "#8172b2"]
fracs = sizes / sizes.sum()
x0 = 0
for f, n, col in zip(fracs, names, colors):
    ax.add_patch(Rectangle((x0, 0), f, 1, facecolor=col, edgecolor="white", linewidth=2))
    ax.text(x0 + f / 2, 0.5, n, ha="center", va="center", color="white", fontsize=11)
    x0 += f
ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
plt.title("Treemap: Expenses")

# 14. Candlestick chart (drawn manually)
plt.figure("Candlestick Chart")
days = np.arange(15)
open_ = 100 + np.cumsum(np.random.randn(15))
close = open_ + np.random.randn(15) * 2
high = np.maximum(open_, close) + np.random.rand(15) * 2
low = np.minimum(open_, close) - np.random.rand(15) * 2
for d, o, c, h, l in zip(days, open_, close, high, low):
    col = "green" if c >= o else "red"
    plt.vlines(d, l, h, color=col)
    plt.bar(d, abs(c - o), bottom=min(o, c), color=col, width=0.6)
plt.title("Candlestick Chart: Stock Price")
plt.xlabel("Day"); plt.ylabel("Price")

# 15. Gantt chart
plt.figure("Gantt Chart")
tasks = ["Design", "Database", "Coding", "Testing", "Deploy"]
start = [0, 2, 4, 8, 11]
duration = [3, 4, 5, 3, 1]
plt.barh(tasks, duration, left=start, color="steelblue")
plt.gca().invert_yaxis()
plt.xlabel("Week")
plt.title("Gantt Chart: Project Schedule")

# 16. Funnel chart
plt.figure("Funnel Chart")
stages = ["Visitors", "Sign-ups", "Trials", "Customers"]
counts = np.array([1000, 600, 300, 100])
plt.barh(stages, counts, left=(counts.max() - counts) / 2, color="mediumseagreen")
plt.gca().invert_yaxis()
plt.title("Funnel Chart: Sales Funnel")

# 17. Polar area chart
plt.figure("Polar Area Chart")
n = 6
theta = np.linspace(0, 2 * np.pi, n, endpoint=False)
r = np.random.randint(3, 10, n)
ax = plt.subplot(polar=True)
ax.bar(theta, r, width=2 * np.pi / n, alpha=0.6, edgecolor="black")
plt.title("Polar Area Chart")

# 18. Violin plot
plt.figure("Violin Plot")
groups = [np.random.normal(m, 8, 200) for m in (50, 60, 70)]
plt.violinplot(groups, showmedians=True)
plt.xticks([1, 2, 3], ["Class A", "Class B", "Class C"])
plt.title("Violin Plot: Marks by Class")

# 19. Density plot (kernel density estimate with numpy only)
plt.figure("Density Plot")
data = np.random.normal(60, 10, 500)
xs = np.linspace(data.min() - 10, data.max() + 10, 300)
bw = 3
density = np.exp(-0.5 * ((xs[:, None] - data[None, :]) / bw) ** 2).sum(axis=1)
density /= (len(data) * bw * np.sqrt(2 * np.pi))
plt.plot(xs, density, color="navy")
plt.fill_between(xs, density, alpha=0.3, color="navy")
plt.title("Density Plot: Exam Marks")
plt.xlabel("Marks"); plt.ylabel("Density")

plt.show()
