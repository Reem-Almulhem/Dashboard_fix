# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import time
# from sklearn.linear_model import LinearRegression

# st.set_page_config(page_title="Pump Simulator with Alerts", layout="wide")
# st.title("🔥 Pump Temperature Live Simulation with Alerts")

# # ---------- زر Enable Alerts ----------
# enable_alerts = st.checkbox("Enable Alerts (Click once to activate sounds)")

# # ---------- إنشاء البيانات ----------
# dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
# temps = []
# for d in dates:
#     base = np.random.uniform(38,50)
#     if 12 <= d.day <= 18:
#         base += (d.day-11)*np.random.uniform(3,5)
#     elif 19 <= d.day <=25:
#         base += (25-d.day)*np.random.uniform(2,4)
#     temps.append(round(base,2))

# df = pd.DataFrame({"Date":dates,"PumpTemperature":temps})

# # ---------- تصنيف الخطورة ----------
# def risk_level(t):
#     if t<55:
#         return "Normal"
#     elif t<70:
#         return "Warning"
#     else:
#         return "Critical"

# df["Risk"] = df["PumpTemperature"].apply(risk_level)

# # ---------- Placeholders ----------
# chart_ph = st.empty()
# status_ph = st.empty()
# audio_ph = st.empty()
# kpi1_ph = st.empty()
# kpi2_ph = st.empty()
# kpi3_ph = st.empty()

# # ---------- Live Plot ----------
# fig, ax = plt.subplots(figsize=(12,4))
# ax.set_xlabel("Date")
# ax.set_ylabel("Temp °C")
# ax.set_title("Pump Temperature Live Monitoring")

# x_vals = []
# y_vals = []

# prev_risk = "Normal"  # لتشغيل الصوت عند التغيير فقط

# # ---------- Loop Live ----------
# for i in range(len(df)):
#     x_vals.append(df["Date"].iloc[i])
#     y_vals.append(df["PumpTemperature"].iloc[i])
    
#     ax.clear()
#     ax.plot(x_vals, y_vals, color='blue', marker='o')
#     ax.axhline(55,color='orange',linestyle='--',label='Warning')
#     ax.axhline(70,color='red',linestyle='--',label='Critical')
#     ax.legend()
#     chart_ph.pyplot(fig)
    
#     # الحالة الحالية
#     temp_now = df["PumpTemperature"].iloc[i]
#     risk_now = df["Risk"].iloc[i]
    
#     # تشغيل الصوت عند تفعيل الزر وفقط عند تغيير الحالة
#     if enable_alerts and risk_now != prev_risk:
#         if risk_now=="Critical":
#             status_ph.error(f"🚨 CRITICAL! Temp = {temp_now} °C")
#             audio_ph.audio(r"C:/Users/LENOVO/Desktop/dashboard/critical.mp3", start_time=0)
#         elif risk_now=="Warning":
#             status_ph.warning(f"⚠️ WARNING Temp = {temp_now} °C")
#             audio_ph.audio(r"C:/Users/LENOVO/Desktop/dashboard/warning.mp3", start_time=0)
#         else:
#             status_ph.success(f"✅ Normal Temp = {temp_now} °C")
#             audio_ph.empty()  # ايقاف الصوت
#         prev_risk = risk_now
#     else:
#         # عرض الحالة بدون صوت إذا لم تتغير
#         if risk_now=="Critical":
#             status_ph.error(f"🚨 CRITICAL! Temp = {temp_now} °C")
#         elif risk_now=="Warning":
#             status_ph.warning(f"⚠️ WARNING Temp = {temp_now} °C")
#         else:
#             status_ph.success(f"✅ Normal Temp = {temp_now} °C")
    
#     # تحديث KPIs حية
#     kpi1_ph.metric("Max Temp", round(max(y_vals),2))
#     kpi2_ph.metric("Critical Days", sum(df["Risk"][:i+1]=="Critical"))
#     kpi3_ph.metric("Warning Days", sum(df["Risk"][:i+1]=="Warning"))
    
#     time.sleep(0.2)

# # ---------- تحليل البيانات ----------
# st.subheader("📋 Data Analysis")
# st.dataframe(df)

# # ---------- التنبؤ ----------
# st.subheader("🔮 Temperature Prediction")
# df["DayIndex"]=range(len(df))
# X=df[["DayIndex"]]
# y=df["PumpTemperature"]
# model=LinearRegression()
# model.fit(X,y)
# df["PredictedTemp"]=model.predict(X)

# # رسم التنبؤ
# fig2, ax2 = plt.subplots(figsize=(12,4))
# ax2.plot(df["Date"],df["PumpTemperature"],label="Actual Temp")
# ax2.plot(df["Date"],df["PredictedTemp"],linestyle="--",color='green',label="Predicted Temp")
# ax2.axhline(55,color='orange',linestyle='--',label='Warning Threshold')
# ax2.axhline(70,color='red',linestyle='--',label='Critical Threshold')
# ax2.legend()
# st.pyplot(fig2)

# # جدول التنبؤ
# st.subheader("📊 Predicted Temperature Table")
# st.dataframe(df[["Date","PumpTemperature","PredictedTemp","Risk"]])
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import time
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="Pump Simulator with Smart Alerts", layout="wide")
st.title("🔥 Pump Temperature Live Simulation with Smart Alerts")

# ---------- Enable Alerts ----------
enable_alerts = st.checkbox("Enable Alerts (Click once to activate sounds)")

# ---------- إنشاء بيانات ----------
dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
temps = []
for d in dates:
    base = np.random.uniform(38,50)
    if 12 <= d.day <= 18:
        base += (d.day-11)*np.random.uniform(3,5)
    elif 19 <= d.day <=25:
        base += (25-d.day)*np.random.uniform(2,4)
    temps.append(round(base,2))

df = pd.DataFrame({"Date":dates,"PumpTemperature":temps})

# ---------- تصنيف الخطورة ----------
def risk_level(t):
    if t<55:
        return "Normal"
    elif t<70:
        return "Warning"
    else:
        return "Critical"

df["Risk"] = df["PumpTemperature"].apply(risk_level)

# ---------- Early Warning ----------
df["TempDiff"] = df["PumpTemperature"].diff()
df["EarlyWarning"] = (df["TempDiff"]>2) & (df["TempDiff"].shift(1)>2) & (df["TempDiff"].shift(2)>2)

# ---------- Placeholders ----------
chart_ph = st.empty()
status_ph = st.empty()
audio_ph = st.empty()
kpi1_ph = st.empty()
kpi2_ph = st.empty()
kpi3_ph = st.empty()

# ---------- Live Plot ----------
fig, ax = plt.subplots(figsize=(12,4))
ax.set_xlabel("Date")
ax.set_ylabel("Temp °C")
ax.set_title("Pump Temperature Live Monitoring")

x_vals = []
y_vals = []

prev_risk = "Normal"

for i in range(len(df)):
    x_vals.append(df["Date"].iloc[i])
    y_vals.append(df["PumpTemperature"].iloc[i])
    
    ax.clear()
    ax.plot(x_vals, y_vals, color='blue', marker='o', label='Temp')
    
    # Early Warning
    if df["EarlyWarning"].iloc[i]:
        ax.scatter(df["Date"].iloc[i], df["PumpTemperature"].iloc[i], color='purple', s=100, label='Early Warning')
    
    ax.axhline(55,color='orange',linestyle='--',label='Warning Threshold')
    ax.axhline(70,color='red',linestyle='--',label='Critical Threshold')
    ax.legend()
    chart_ph.pyplot(fig)
    
    # الحالة الحالية
    temp_now = df["PumpTemperature"].iloc[i]
    risk_now = df["Risk"].iloc[i]
    
    # تشغيل الصوت عند تفعيل الزر وفقط عند تغير الحالة
    if enable_alerts and risk_now != prev_risk:
        if risk_now=="Critical":
            status_ph.error(f"🚨 CRITICAL! Temp = {temp_now} °C")
            audio_ph.audio(r"C:/Users/LENOVO/Desktop/dashboard/critical.mp3", start_time=0)
        elif risk_now=="Warning":
            status_ph.warning(f"⚠️ WARNING Temp = {temp_now} °C")
            audio_ph.audio(r"C:/Users/LENOVO/Desktop/dashboard/warning.mp3", start_time=0)
        else:
            status_ph.success(f"✅ Normal Temp = {temp_now} °C")
            audio_ph.empty()
        prev_risk = risk_now
    else:
        if risk_now=="Critical":
            status_ph.error(f"🚨 CRITICAL! Temp = {temp_now} °C")
        elif risk_now=="Warning":
            status_ph.warning(f"⚠️ WARNING Temp = {temp_now} °C")
        else:
            status_ph.success(f"✅ Normal Temp = {temp_now} °C")
    
    # KPIs حية
    kpi1_ph.metric("Max Temp", round(max(y_vals),2))
    kpi2_ph.metric("Critical Days", sum(df["Risk"][:i+1]=="Critical"))
    kpi3_ph.metric("Warning Days", sum(df["Risk"][:i+1]=="Warning"))
    
    time.sleep(0.2)

# ---------- تحليل البيانات ----------
st.subheader("📋 Data Analysis")
st.dataframe(df)

# ---------- التنبؤ ----------
st.subheader("🔮 Temperature Prediction")
df["DayIndex"] = range(len(df))
X = df[["DayIndex"]]
y = df["PumpTemperature"]
model = LinearRegression()
model.fit(X,y)
df["PredictedTemp"] = model.predict(X)

fig2, ax2 = plt.subplots(figsize=(12,4))
ax2.plot(df["Date"], df["PumpTemperature"], label="Actual Temp")
ax2.plot(df["Date"], df["PredictedTemp"], linestyle="--", color='green', label="Predicted Temp")
ax2.axhline(55,color='orange',linestyle='--',label='Warning Threshold')
ax2.axhline(70,color='red',linestyle='--',label='Critical Threshold')
ax2.legend()
st.pyplot(fig2)

# جدول التنبؤ
st.subheader("📊 Predicted Temperature Table")
st.dataframe(df[["Date","PumpTemperature","PredictedTemp","Risk"]])
