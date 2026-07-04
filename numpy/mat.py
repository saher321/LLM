import matplotlib.pyplot as plt


impressions = [1000, 2000, 3000, 4000]
clicks = [100, 250, 350, 500]

# plt.scatter(impressions, clicks)

plt.xlabel("Impressions")
plt.ylabel("Clicks")
plt.title("Impressions vs Clicks")

plt.show()
plt.plot(impressions, clicks)
plt.savefig("traffic_report.png")