
import pandas as pd


n = int(input())

data = []

for i in range(n):
    name, marks, attendance = input().split()

    data.append({
        "Name": name,
        "Marks": int(marks),
        "Attendance": int(attendance)
    })


df = pd.DataFrame(data)

eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]


eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)


if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))
    print("Total Eligible:", len(eligible))
