import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")

print("--- The data ---")
print(df)

print("\n--- Just one column ---")
print(df["food"])

print("\n--- Adding a total column (price x quantity) ---")
df["total"] = df["price"] * df["quantity"]
print(df)

print("\n--- Quick answers ---")
print("Total money made:", df["total"].sum(), "FCFA")
print("Average sale:", round(df["total"].mean()), "FCFA")
print("Biggest sale:", df["total"].max(), "FCFA")
print("Number of sales:", len(df))

print("\n--- Only eru sales ---")
eru = df[df["food"] == "eru"]
print(eru)
print("Eru money:", eru["total"].sum(), "FCFA")

print("\n--- Big sales (3000 FCFA or more) ---")
print(df[df["total"] >= 3000])

print("\n--- Money made per food ---")
print(df.groupby("food")["total"].sum())

print("\n--- Best-selling food, from highest to lowest ---")
print(df.groupby("food")["total"].sum().sort_values(ascending=False))

print("\n--- Money made per day, best first ---")
print(df.groupby("day")["total"].sum().sort_values(ascending=False))

print("\n--- Best day ---")
daily = df.groupby("day")["total"].sum()
print("Biggest money day:", daily.idxmax(), "with", daily.max(), "FCFA")

print("\n--- Koki sold ---")
koki = df[df["food"] == "koki"]
print(koki)
print("Koki sold:", koki["quantity"].sum(), "pieces")

print("\n--- Sales with 4 or more pieces ---")
print(df[df["quantity"] >= 4])

plt.figure()
per_food = df.groupby("food")["total"].sum() 
per_food = per_food.sort_values(ascending=False)
per_food.plot(kind="bar", rot=0, color="green")
plt.title("Money made per food")
plt.xlabel("Food")
plt.ylabel("FCFA")
plt.tight_layout()
plt.savefig("money_per_food.png")
plt.show()

plt.figure() 
per_day = df.groupby("day")["total"].sum()
per_day = per_day.reindex(["Mon", "Tue", "Wed", "Thu"])
per_day.plot(kind="line", marker="o", ylim=0) 
plt.title("Money made per day")
plt.xlabel("Day")
plt.ylabel("FCFA")
plt.tight_layout()
plt.savefig("money_per_day.png")
plt.show()

plt.figure()
per_food = df.groupby("food")["total"].sum()
per_food.plot(kind="pie", autopct="%1.1f%%")
plt.title("Share of money per food")
plt.ylabel("")
plt.tight_layout()
plt.savefig("share_per_food.png")
plt.show()
