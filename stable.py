import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="Pump Temperature Dashboard", layout="wide")

st.title("🔥 Pump Temperature Risk Dashboard")

# -------------------------
# إنشاء البيانات (نفس السابق)
# -------------------------
dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")

temps = []
for d in dates:
    day = d.day
    base = np.random.uniform(38, 50)

    if 12 <= day <= 18:
        temp = base + (day - 11) * np.random.uniform(3, 5)
    elif 19 <= day <= 25:
        temp = base + (25 - day) * np.random.uniform(2, 4)
    else:
        temp = base

    temps.append(round(temp, 2))

df = pd.DataFrame({
    "Date": dates,
    "PumpTemperature": temps
})

# -------------------------
# تصنيف الخطورة
# -------------------------
def risk_level(t):
    if t < 55:
        return "Normal"
    elif t < 70:
        return "Warning"
    else:
        return "Critical"

df["Risk"] = df["PumpTemperature"].apply(risk_level)

# -------------------------
# مؤشرات سريعة (KPIs)
# -------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Max Temperature (°C)", round(df["PumpTemperature"].max(), 2))
col2.metric("Critical Days", (df["Risk"] == "Critical").sum())
col3.metric("Warning Days", (df["Risk"] == "Warning").sum())

# -------------------------
# الرسم الرئيسي
# -------------------------
st.subheader("📈 Pump Temperature Over Time")

fig, ax = plt.subplots(figsize=(12,4))
ax.plot(df["Date"], df["PumpTemperature"], label="Pump Temp")
ax.axhline(55, linestyle="--")
ax.axhline(70, linestyle="--")
ax.set_xlabel("Date")
ax.set_ylabel("Temperature °C")
ax.legend()

st.pyplot(fig)

# -------------------------
# تحذير مبكر (ارتفاع تدريجي)
# -------------------------
df["TempDiff"] = df["PumpTemperature"].diff()
df["EarlyWarning"] = (
    (df["TempDiff"] > 2) &
    (df["TempDiff"].shift(1) > 2) &
    (df["TempDiff"].shift(2) > 2)
)

st.subheader("🚨 Early Warning Days")
st.dataframe(df[df["EarlyWarning"] == True][["Date", "PumpTemperature"]])

# -------------------------
# التنبؤ
# -------------------------
st.subheader("🔮 Temperature Prediction")

df["DayIndex"] = range(len(df))
X = df[["DayIndex"]]
y = df["PumpTemperature"]

model = LinearRegression()
model.fit(X, y)
df["PredictedTemp"] = model.predict(X)

fig2, ax2 = plt.subplots(figsize=(12,4))
ax2.plot(df["Date"], df["PumpTemperature"], label="Actual")
ax2.plot(df["Date"], df["PredictedTemp"], linestyle="--", label="Predicted")
ax2.legend()

st.pyplot(fig2)

# -------------------------
# جدول البيانات
# -------------------------
st.subheader("📋 Data Preview")
st.dataframe(df.head(30))

