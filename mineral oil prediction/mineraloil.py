import numpy as np
import matplotlib.pyplot as plt

from matplotlib.patches import Rectangle, Circle
from mpl_toolkits.mplot3d import Axes3D

np.random.seed(10)

years = np.array([2021, 2022, 2023, 2024, 2025, 2026])

price = np.array([80, 85, 90, 95, 100, 108])
demand = np.array([60, 65, 70, 75, 80, 88])
supply = np.array([70, 72, 75, 78, 82, 85])
production = np.array([50, 55, 60, 65, 70, 76])
consumption = np.array([45, 50, 55, 60, 65, 72])
imports = np.array([30, 35, 40, 45, 50, 56])
exports = np.array([25, 30, 35, 40, 45, 49])

values = np.array([price, demand, supply, production,
                   consumption, imports, exports])

names = ["Price", "Demand", "Supply", "Production",
         "Consumption", "Imports", "Exports"]

def chart(title):
    fig = plt.figure(figsize=(7, 5))
    ax = fig.add_subplot(111)
    ax.set_title(title)
    return fig, ax

def finish(fig):
    plt.tight_layout()
    plt.show()
    plt.close(fig)

# 1. Line Chart
fig, ax = chart("1. Mineral Oil Price - Line Chart")
ax.plot(years, price, marker='o')
finish(fig)

# 2. Bar Chart
fig, ax = chart("2. Demand - Bar Chart")
ax.bar(years, demand)
finish(fig)

# 3. Horizontal Bar Chart
fig, ax = chart("3. Supply - Horizontal Bar")
ax.barh(years, supply)
finish(fig)

# 4. Grouped Bar Chart
fig, ax = chart("4. Production and Consumption")
x = np.arange(len(years))
ax.bar(x-0.2, production, width=0.4, label="Production")
ax.bar(x+0.2, consumption, width=0.4, label="Consumption")
ax.set_xticks(x, years)
ax.legend()
finish(fig)

# 5. Stacked Bar Chart
fig, ax = chart("5. Stacked Bar Chart")
ax.bar(years, imports, label="Imports")
ax.bar(years, exports, bottom=imports, label="Exports")
ax.legend()
finish(fig)

# 6. Pie Chart
fig, ax = chart("6. Market Share - Pie Chart")
ax.pie(values[:, -1], labels=names, autopct='%1.1f%%')
finish(fig)

# 7. Donut Chart
fig, ax = chart("7. Donut Chart")
ax.pie(values[:, -1], labels=names, wedgeprops=dict(width=0.4))
finish(fig)

# 8. Scatter Plot
fig, ax = chart("8. Price vs Demand")
ax.scatter(price, demand)
finish(fig)

# 9. Bubble Chart
fig, ax = chart("9. Bubble Chart")
ax.scatter(years, price, s=demand*10)
finish(fig)

# 10. Histogram
fig, ax = chart("10. Price Histogram")
ax.hist(price, bins=5)
finish(fig)

# 11. Box Plot
fig, ax = chart("11. Box Plot")
ax.boxplot(values.T, labels=names)
ax.tick_params(axis='x', rotation=30)
finish(fig)

# 12. Violin Plot
fig, ax = chart("12. Violin Plot")
ax.violinplot(values.T)
ax.set_xticks(range(1, 8), names)
ax.tick_params(axis='x', rotation=30)
finish(fig)

# 13. Area Chart
fig, ax = chart("13. Area Chart")
ax.fill_between(years, price)
finish(fig)

# 14. Stacked Area Chart
fig, ax = chart("14. Stacked Area Chart")
ax.stackplot(years, price, demand, supply,
             labels=["Price", "Demand", "Supply"])
ax.legend()
finish(fig)

# 15. Step Chart
fig, ax = chart("15. Step Chart")
ax.step(years, price, where='mid')
finish(fig)

# 16. Stem Plot
fig, ax = chart("16. Stem Plot")
ax.stem(years, demand)
finish(fig)

# 17. Heatmap
fig, ax = chart("17. Heatmap")
im = ax.imshow(values, aspect='auto')
ax.set_yticks(range(7), names)
ax.set_xticks(range(6), years)
fig.colorbar(im)
finish(fig)

# 18. Contour Plot
fig, ax = chart("18. Contour Plot")
X, Y = np.meshgrid(np.arange(6), np.arange(7))
Z = values
ax.contourf(X, Y, Z, levels=10)
finish(fig)

# 19. Hexbin Plot
fig, ax = chart("19. Hexbin Plot")
ax.hexbin(price, demand, gridsize=8)
finish(fig)

# 20. Error Bar Chart
fig, ax = chart("20. Error Bar Chart")
ax.errorbar(years, price, yerr=3, marker='o')
finish(fig)

# 21. Waterfall Chart
fig, ax = chart("21. Waterfall Chart")
changes = [80, 5, 5, 5, 5, 8]
starts = [0, 80, 85, 90, 95, 100]
ax.bar(range(6), changes, bottom=starts)
ax.set_xticks(range(6), ["2021", "Change 1", "Change 2",
                         "Change 3", "Change 4", "2026"])
finish(fig)

# 22. Funnel Chart
fig, ax = chart("22. Funnel Chart")
funnel = [100, 85, 70, 55, 40]
ax.barh(range(5), funnel)
ax.invert_yaxis()
finish(fig)

# 23. Radar Chart
fig = plt.figure(figsize=(7, 5))
ax = fig.add_subplot(111, polar=True)
angles = np.linspace(0, 2*np.pi, 7, endpoint=False)
radar = values[:, -1]
ax.plot(np.r_[angles, angles[0]], np.r_[radar, radar[0]])
ax.set_title("23. Radar Chart")
finish(fig)

# 24. Polar Chart
fig = plt.figure(figsize=(7, 5))
ax = fig.add_subplot(111, polar=True)
ax.plot(angles, radar, marker='o')
ax.set_title("24. Polar Chart")
finish(fig)

# 25. Pareto Chart
fig, ax = chart("25. Pareto Chart")
sorted_values = np.sort(values[:, -1])[::-1]
ax.bar(names, sorted_values)
ax.tick_params(axis='x', rotation=30)
finish(fig)

# 26. Lollipop Chart
fig, ax = chart("26. Lollipop Chart")
ax.stem(years, price)
finish(fig)

# 27. Dumbbell Chart
fig, ax = chart("27. Dumbbell Chart")
ax.hlines(range(7), values[:, 0], values[:, -1])
ax.scatter(values[:, 0], range(7), label="2021")
ax.scatter(values[:, -1], range(7), label="2026")
ax.set_yticks(range(7), names)
ax.legend()
finish(fig)

# 28. Slope Chart
fig, ax = chart("28. Slope Chart")
for i in range(7):
    ax.plot([2021, 2026], [values[i, 0], values[i, -1]],
            marker='o', label=names[i])
ax.legend()
finish(fig)

# 29. Density Plot
fig, ax = chart("29. Density Plot")
for i in range(3):
    ax.hist(values[i], bins=6, density=True,
            histtype='step', label=names[i])
ax.legend()
finish(fig)

# 30. Cumulative Histogram
fig, ax = chart("30. Cumulative Histogram")
ax.hist(price, bins=6, cumulative=True)
finish(fig)

# 31. Treemap
fig, ax = chart("31. Treemap")
sizes = values[:, -1]
left = 0
for i, size in enumerate(sizes):
    width = size / sum(sizes)
    ax.add_patch(Rectangle((left, 0), width, 1))
    ax.text(left+width/2, 0.5, names[i],
            ha='center', rotation=90)
    left += width
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
finish(fig)

# 32. Sunburst-style Chart
fig, ax = chart("32. Sunburst Chart")
ax.pie(values[:, -1], radius=1,
       labels=names, wedgeprops=dict(width=0.4))
finish(fig)

# 33. Sankey Diagram
fig, ax = chart("33. Sankey Diagram")
ax.axis('off')
ax.text(0.1, 0.5, "Oil Supply", fontsize=14)
ax.text(0.5, 0.7, "Processing", fontsize=14)
ax.text(0.8, 0.5, "Consumers", fontsize=14)
ax.annotate("", xy=(0.45, 0.65), xytext=(0.2, 0.5),
            arrowprops=dict(arrowstyle="->"))
ax.annotate("", xy=(0.78, 0.55), xytext=(0.65, 0.65),
            arrowprops=dict(arrowstyle="->"))
finish(fig)

# 34. Gantt Chart
fig, ax = chart("34. Gantt Chart")
tasks = ["Exploration", "Production", "Transport",
         "Refining", "Distribution"]
for i in range(5):
    ax.barh(tasks[i], 2, left=i)
finish(fig)

# 35. Timeline Chart
fig, ax = chart("35. Timeline Chart")
ax.plot(years, np.ones(6), marker='o')
ax.set_yticks([])
finish(fig)

# 36. Candlestick Chart
fig, ax = chart("36. Candlestick Chart")
for i in range(6):
    low = price[i]-5
    high = price[i]+5
    ax.vlines(years[i], low, high)
    ax.bar(years[i], 5, bottom=price[i]-2.5, width=0.5)
finish(fig)

# 37. OHLC Chart
fig, ax = chart("37. OHLC Chart")
for i in range(6):
    opening = price[i]-2
    closing = price[i]+2
    ax.vlines(years[i], price[i]-5, price[i]+5)
    ax.hlines(opening, years[i]-0.2, years[i], linewidth=2)
    ax.hlines(closing, years[i], years[i]+0.2, linewidth=2)
finish(fig)

# 38. 3D Line Chart
fig = plt.figure(figsize=(7, 5))
ax = fig.add_subplot(111, projection='3d')
ax.plot(years, price, demand)
ax.set_title("38. 3D Line Chart")
plt.show()
plt.close(fig)

# 39. 3D Scatter Plot
fig = plt.figure(figsize=(7, 5))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(years, price, demand)
ax.set_title("39. 3D Scatter Plot")
plt.show()
plt.close(fig)

# 40. 3D Surface Plot
fig = plt.figure(figsize=(7, 5))
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z)
ax.set_title("40. 3D Surface Plot")
plt.show()
plt.close(fig)

# 41. 3D Bar Chart
fig = plt.figure(figsize=(7, 5))
ax = fig.add_subplot(111, projection='3d')
ax.bar3d(np.arange(6), np.zeros(6), np.zeros(6),
         0.5, 0.5, price)
ax.set_title("41. 3D Bar Chart")
plt.show()
plt.close(fig)

# 42. Streamgraph-style Chart
fig, ax = chart("42. Streamgraph")
ax.stackplot(years, price, demand, supply,
             baseline='wiggle')
finish(fig)

# 43. Waffle Chart
fig, ax = chart("43. Waffle Chart")
blocks = np.repeat(np.arange(7), 10)
ax.scatter(np.arange(70)%10, np.arange(70)//10,
           c=blocks, marker='s', s=150)
finish(fig)

# 44. Pictogram Chart
fig, ax = chart("44. Pictogram Chart")
ax.bar(names, values[:, -1])
ax.set_ylabel("Oil Value")
ax.tick_params(axis='x', rotation=30)
finish(fig)

# 45. Marimekko Chart
fig, ax = chart("45. Marimekko Chart")
left = 0
for i, size in enumerate(values[:, -1]):
    width = size/sum(values[:, -1])
    ax.bar(left+width/2, 1, width=width)
    left += width
finish(fig)

# 46. Mosaic-style Plot
fig, ax = chart("46. Mosaic Plot")
ax.bar(names, values[:, -1])
ax.tick_params(axis='x', rotation=30)
finish(fig)

# 47. Calendar Heatmap-style Chart
fig, ax = chart("47. Calendar Heatmap")
calendar = np.random.randint(40, 100, (5, 7))
ax.imshow(calendar, aspect='auto')
ax.set_title("47. Calendar Heatmap")
finish(fig)

# 48. Gauge Chart
fig, ax = chart("48. Gauge Chart")
ax.pie([70, 30], startangle=180,
       colors=None, counterclock=False)
ax.text(0, 0, "70%", ha='center', fontsize=20)
finish(fig)

# 49. Bullet Chart
fig, ax = chart("49. Bullet Chart")
ax.barh(["2026 Oil Target"], [100])
ax.plot([108], [0], marker='o', markersize=10)
finish(fig)

# 50. Network Graph
fig, ax = chart("50. Network Graph")
points = np.array([[0, 1], [1, 2], [2, 1],
                   [1, 0], [3, 1], [2, 2]])
edges = [(0,1), (1,2), (0,3), (2,4), (2,5), (3,4)]
for a, b in edges:
    ax.plot([points[a,0], points[b,0]],
            [points[a,1], points[b,1]])
ax.scatter(points[:,0], points[:,1], s=200)
ax.set_title("50. Mineral Oil Network Graph")
finish(fig)

print("All 50 different chart types displayed successfully!")