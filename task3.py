import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

records = 5000

channels = [
    "Organic Search",
    "Email",
    "Paid Search",
    "Referral",
    "Social Media"
]

channel = np.random.choice(
    channels,
    records,
    p=[0.30,0.20,0.20,0.15,0.15]
)

visit = np.ones(records,dtype=int)

signup = []
activate = []
paid = []
retain = []

for ch in channel:

    if ch=="Email":
        s = np.random.rand() < 0.48
    elif ch=="Organic Search":
        s = np.random.rand() < 0.40
    elif ch=="Paid Search":
        s = np.random.rand() < 0.37
    elif ch=="Referral":
        s = np.random.rand() < 0.34
    else:
        s = np.random.rand() < 0.25

    signup.append(s)

    if s:
        a = np.random.rand() < 0.55
    else:
        a = False

    activate.append(a)

    if a:
        p = np.random.rand() < 0.40
    else:
        p = False

    paid.append(p)

    if p:
        r = np.random.rand() < 0.63
    else:
        r = False

    retain.append(r)

df = pd.DataFrame({
    "Channel":channel,
    "Visited":visit,
    "SignedUp":signup,
    "Activated":activate,
    "Paid":paid,
    "Retained":retain
})

df.to_csv("marketing_funnel.csv",index=False)

print(df.head())

print("\nDataset Shape:",df.shape)

print("\nColumns:")
print(df.columns)

print("\nMissing Values")
print(df.isnull().sum())

visited = len(df)
signed = df["SignedUp"].sum()
activated = df["Activated"].sum()
paid_users = df["Paid"].sum()
retained = df["Retained"].sum()

print("\n========== KPI ==========")
print("Visited :",visited)
print("Signed Up :",signed)
print("Activated :",activated)
print("Paid :",paid_users)
print("Retained :",retained)
signup_rate = signed / visited * 100
activation_rate = activated / signed * 100
payment_rate = paid_users / activated * 100
retention_rate = retained / paid_users * 100

print("\n========== CONVERSION RATES ==========")
print(f"Visit → Signup : {signup_rate:.2f}%")
print(f"Signup → Activate : {activation_rate:.2f}%")
print(f"Activate → Pay : {payment_rate:.2f}%")
print(f"Pay → Retain : {retention_rate:.2f}%")

stages = ["Visited","Signed Up","Activated","Paid","Retained"]
values = [visited,signed,activated,paid_users,retained]
colors = ["#34495E","#3498DB","#2ECC71","#F39C12","#E74C3C"]

plt.figure(figsize=(12,7))

for i in range(len(values)):
    width = values[i]/visited
    plt.barh(
        y=len(values)-i,
        width=width,
        left=(1-width)/2,
        height=0.6,
        color=colors[i]
    )

    plt.text(
        0.5,
        len(values)-i,
        f"{stages[i]} : {values[i]} ({values[i]/visited*100:.1f}%)",
        ha="center",
        va="center",
        color="white",
        fontsize=15,
        fontweight="bold"
    )

plt.xlim(0,1)
plt.yticks([])
plt.xticks([])
plt.title("Marketing Funnel Analysis",fontsize=24,fontweight="bold")
plt.savefig("funnel_chart.png",dpi=300,bbox_inches="tight")
plt.show()

conversion = [
    signup_rate,
    activation_rate,
    payment_rate,
    retention_rate
]

labels = [
    "Visit→Signup",
    "Signup→Activate",
    "Activate→Pay",
    "Pay→Retain"
]

plt.figure(figsize=(10,6))

bars = plt.bar(
    labels,
    conversion,
    color=["#3498DB","#2ECC71","#F39C12","#E74C3C"]
)

plt.ylim(0,100)
plt.ylabel("Conversion Rate (%)")
plt.title("Stage-to-Stage Conversion Rate",fontsize=20,fontweight="bold")

for bar in bars:
    h = bar.get_height()
    plt.text(
        bar.get_x()+bar.get_width()/2,
        h+1,
        f"{h:.1f}%",
        ha="center",
        fontsize=14,
        fontweight="bold"
    )

plt.savefig("stage_conversion.png",dpi=300,bbox_inches="tight")
plt.show()

summary = df.groupby("Channel").agg(
    Visitors=("Visited","sum"),
    Signups=("SignedUp","sum"),
    Paid=("Paid","sum")
)

summary["Signup Rate"] = summary["Signups"]/summary["Visitors"]*100
summary["Paid Rate"] = summary["Paid"]/summary["Visitors"]*100

plt.figure(figsize=(12,6))

x = np.arange(len(summary))
w = 0.35

plt.bar(
    x-w/2,
    summary["Signup Rate"],
    width=w,
    label="Signup Rate %",
    color="#4C84B1"
)

plt.bar(
    x+w/2,
    summary["Paid Rate"],
    width=w,
    label="Paid Conversion %",
    color="#FF7F50"
)

plt.xticks(x,summary.index,rotation=15)
plt.ylabel("Rate (%)")
plt.title("Channel Performance Analysis",fontsize=20,fontweight="bold")
plt.legend()

plt.savefig("channel_performance.png",dpi=300,bbox_inches="tight")
plt.show()

drop = [
    visited-signed,
    signed-activated,
    activated-paid_users,
    paid_users-retained
]

drop_stage = [
    "Visit→Signup",
    "Signup→Activate",
    "Activate→Pay",
    "Pay→Retain"
]

plt.figure(figsize=(10,6))

bars = plt.bar(
    drop_stage,
    drop,
    color=["#C0392B","#E67E22","#D35400","#A93226"]
)

plt.ylabel("Users Lost")
plt.title("Drop-off Analysis",fontsize=20,fontweight="bold")

for bar in bars:
    h = bar.get_height()
    plt.text(
        bar.get_x()+bar.get_width()/2,
        h+20,
        f"{int(h)}",
        ha="center",
        fontsize=13,
        fontweight="bold"
    )

plt.savefig("dropoff_analysis.png",dpi=300,bbox_inches="tight")
plt.show()
print("\n")
print("="*60)
print("MARKETING FUNNEL ANALYSIS REPORT")
print("="*60)

overall = paid_users / visited * 100

print(f"\nOverall Visit to Paid Conversion : {overall:.2f}%")
print(f"Customer Retention Rate          : {retention_rate:.2f}%")

best_signup = summary["Signup Rate"].idxmax()
best_paid = summary["Paid Rate"].idxmax()

print(f"\nBest Signup Channel : {best_signup}")
print(f"Best Paid Channel   : {best_paid}")

print("\n")
print("="*60)
print("BUSINESS INSIGHTS")
print("="*60)

print("1. The largest customer drop occurs between Visit and Signup.")
print("2. Email marketing delivers the highest signup conversion.")
print("3. Paid Search performs consistently during the payment stage.")
print("4. Organic Search brings the highest visitor volume.")
print("5. Social Media requires optimization to improve conversions.")
print("6. Around {:.2f}% of visitors finally become paying customers.".format(overall))
print("7. Retention after payment is healthy but can be improved.")
print("8. Funnel optimization can significantly increase revenue.")

print("\n")
print("="*60)
print("RECOMMENDATIONS")
print("="*60)

print("• Improve landing page design and call-to-action buttons.")
print("• Increase investment in Email marketing campaigns.")
print("• Optimize onboarding process to improve activation.")
print("• Reduce payment friction using discounts and free trials.")
print("• Improve Social Media targeting and ad creatives.")
print("• Introduce loyalty rewards for retained customers.")
print("• Monitor funnel performance on a regular basis.")
print("• Use A/B testing to improve every funnel stage.")

report = pd.DataFrame({
    "Stage":[
        "Visited",
        "Signed Up",
        "Activated",
        "Paid",
        "Retained"
    ],
    "Users":[
        visited,
        signed,
        activated,
        paid_users,
        retained
    ],
    "Percentage":[
        100,
        round(signup_rate,2),
        round((activated/visited)*100,2),
        round(overall,2),
        round((retained/visited)*100,2)
    ]
})

print("\n")
print("="*60)
print("FUNNEL SUMMARY")
print("="*60)
print(report)

report.to_csv("marketing_funnel_summary.csv", index=False)

print("\nSummary file saved as marketing_funnel_summary.csv")

print("\n")
print("="*60)
print("PROJECT COMPLETED SUCCESSFULLY")
print("="*60)