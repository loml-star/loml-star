import matplotlib.pyplot as plt
import seaborn as sns

# Sample steam data - average temperature and usage per month
steam = {
    'temp': [25, 30, 35, 40, 45, 50, 55, 60, 65, 70],
    'usage': [190, 220, 270, 290, 370, 420, 450, 540, 620, 670]
}

ax = sns.scatterplot(data=steam,
                    x="temp",
                    y="usage")

# Save the plot instead of showing it (for headless environment)
plt.savefig('steam_scatterplot.png', dpi=150, bbox_inches='tight')
print("Scatterplot saved as 'steam_scatterplot.png'")

# Also show the plot if display is available
try:
    plt.show()
except:
    pass