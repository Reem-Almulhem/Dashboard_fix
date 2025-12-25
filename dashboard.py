# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# from sklearn.linear_model import LinearRegression
# import time


# st.set_page_config(page_title="Pump Temperature Dashboard", layout="wide")

# st.title("🔥 Pump Temperature Risk Dashboard")

# # -------------------------
# # إنشاء البيانات (نفس السابق)
# # -------------------------
# dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")

# temps = []
# for d in dates:
#     day = d.day
#     base = np.random.uniform(38, 50)

#     if 12 <= day <= 18:
#         temp = base + (day - 11) * np.random.uniform(3, 5)
#     elif 19 <= day <= 25:
#         temp = base + (25 - day) * np.random.uniform(2, 4)
#     else:
#         temp = base

#     temps.append(round(temp, 2))

# df = pd.DataFrame({
#     "Date": dates,
#     "PumpTemperature": temps
# })

# # -------------------------
# # تصنيف الخطورة
# # -------------------------
# def risk_level(t):
#     if t < 55:
#         return "Normal"
#     elif t < 70:
#         return "Warning"
#     else:
#         return "Critical"

# df["Risk"] = df["PumpTemperature"].apply(risk_level)
# # -------------------------
# # تشغيل صوت حسب مستوى الخطورة
# # -------------------------

# latest_risk = df.iloc[-1]["Risk"]

# st.subheader("🔊 Alarm System")

# if latest_risk == "Critical":
#     st.error("🚨 CRITICAL TEMPERATURE! STOP THE PUMP")
#     st.audio("critical.mp3", autoplay=True)

# elif latest_risk == "Warning":
#     st.warning("⚠️ WARNING: Temperature Rising")
#     st.audio("warning.mp3", autoplay=True)

# else:
#     st.success("✅ Pump Status: Normal")

# # -------------------------
# # مؤشرات سريعة (KPIs)
# # -------------------------
# col1, col2, col3 = st.columns(3)

# col1.metric("Max Temperature (°C)", round(df["PumpTemperature"].max(), 2))
# col2.metric("Critical Days", (df["Risk"] == "Critical").sum())
# col3.metric("Warning Days", (df["Risk"] == "Warning").sum())

# # -------------------------
# # الرسم الرئيسي
# # -------------------------
# # st.subheader("📈 Pump Temperature Over Time")

# # fig, ax = plt.subplots(figsize=(12,4))
# # ax.plot(df["Date"], df["PumpTemperature"], label="Pump Temp")
# # ax.axhline(55, linestyle="--")
# # ax.axhline(70, linestyle="--")
# # ax.set_xlabel("Date")
# # ax.set_ylabel("Temperature °C")
# # ax.legend()

# # st.pyplot(fig)
# st.subheader("📈 Live Pump Temperature Monitoring")

# chart_placeholder = st.empty()
# status_placeholder = st.empty()
# audio_placeholder = st.empty()

# live_df = pd.DataFrame(columns=["Date", "PumpTemperature"])
# for i in range(len(df)):
#     new_row = df.iloc[i:i+1]
#     live_df = pd.concat([live_df, new_row])

#     # رسم متحرك
#     chart_placeholder.line_chart(
#         live_df.set_index("Date")["PumpTemperature"]
#     )

#     # حالة المضخة
#     current_temp = new_row["PumpTemperature"].values[0]
#     current_risk = new_row["Risk"].values[0]

#     if current_risk == "Critical":
#         status_placeholder.error(
#             f"🚨 CRITICAL! Temp = {current_temp} °C"
#         )
#         audio_placeholder.audio("critical.mp3", autoplay=True)

#     elif current_risk == "Warning":
#         status_placeholder.warning(
#             f"⚠️ WARNING Temp = {current_temp} °C"
#         )
#         audio_placeholder.audio("warning.mp3", autoplay=True)

#     else:
#         status_placeholder.success(
#             f"✅ Normal Temp = {current_temp} °C"
#         )

#     time.sleep(0.3)  # سرعة الحركة (عدليها)

# # -------------------------
# # تحذير مبكر (ارتفاع تدريجي)
# # -------------------------
# df["TempDiff"] = df["PumpTemperature"].diff()
# df["EarlyWarning"] = (
#     (df["TempDiff"] > 2) &
#     (df["TempDiff"].shift(1) > 2) &
#     (df["TempDiff"].shift(2) > 2)
# )

# st.subheader("🚨 Early Warning Days")
# st.dataframe(df[df["EarlyWarning"] == True][["Date", "PumpTemperature"]])

# # -------------------------
# # التنبؤ
# # -------------------------
# st.subheader("🔮 Temperature Prediction")

# df["DayIndex"] = range(len(df))
# X = df[["DayIndex"]]
# y = df["PumpTemperature"]

# model = LinearRegression()
# model.fit(X, y)
# df["PredictedTemp"] = model.predict(X)

# fig2, ax2 = plt.subplots(figsize=(12,4))
# ax2.plot(df["Date"], df["PumpTemperature"], label="Actual")
# ax2.plot(df["Date"], df["PredictedTemp"], linestyle="--", label="Predicted")
# ax2.legend()

# st.pyplot(fig2)

# # -------------------------
# # جدول البيانات
# # -------------------------
# st.subheader("📋 Data Preview")
# st.dataframe(df.head(30))
# import streamlit as st
# import pandas as pd
# import numpy as np
# import time

# st.set_page_config(page_title="Pump Dashboard", layout="wide")
# st.title("🔥 Pump Temperature Live Dashboard")

# # -------------------------
# # إنشاء البيانات
# # -------------------------
# dates = pd.date_range("2024-01-01", periods=50)
# temps = np.random.randint(40, 80, size=50)
# risks = ["Normal" if t<55 else "Warning" if t<70 else "Critical" for t in temps]
# df = pd.DataFrame({"Date": dates, "Temp": temps, "Risk": risks})

# # -------------------------
# # المنحنى الحي
# # -------------------------
# st.subheader("📈 Live Pump Temperature")
# chart_placeholder = st.empty()
# status_placeholder = st.empty()
# audio_placeholder = st.empty()

# live_df = pd.DataFrame(columns=["Date","Temp"])

# for i in range(len(df)):
#     new_row = df.iloc[i:i+1]
#     live_df = pd.concat([live_df,new_row])
    
#     # تحديث المنحنى تدريجيًا
#     if i == 0:
#         chart = chart_placeholder.line_chart(live_df.set_index("Date")["Temp"])
#     else:
#         chart.add_rows(new_row.set_index("Date")["Temp"])
    
#     # الحالة الحالية
#     temp_now = new_row["Temp"].values[0]
#     risk_now = new_row["Risk"].values[0]
    
#     if risk_now == "Critical":
#         status_placeholder.error(f"🚨 CRITICAL! Temp = {temp_now} °C")
#         audio_placeholder.markdown(f"""
#         <audio autoplay>
#           <source src="file:///C:/Users/LENOVO/Desktop/dashboard/critical.mp3" type="audio/mpeg">
#         </audio>
#         """, unsafe_allow_html=True)
#     elif risk_now == "Warning":
#         status_placeholder.warning(f"⚠️ WARNING Temp = {temp_now} °C")
#         audio_placeholder.markdown(f"""
#         <audio autoplay>
#           <source src="file:///C:/Users/LENOVO/Desktop/dashboard/warning.mp3" type="audio/mpeg">
#         </audio>
#         """, unsafe_allow_html=True)
#     else:
#         status_placeholder.success(f"✅ Normal Temp = {temp_now} °C")
    
#     time.sleep(0.3)  # سرعة الحركة

# import streamlit as st
# import pandas as pd
# import numpy as np

# st.set_page_config(page_title="Pump Dashboard", layout="wide")
# st.title("🔥 Pump Temperature Live Dashboard")

# # -------------------------
# # بيانات تجريبية
# # -------------------------
# dates = pd.date_range("2024-01-01", periods=50)
# temps = np.random.randint(40, 80, size=50)
# risks = ["Normal" if t<55 else "Warning" if t<70 else "Critical" for t in temps]
# df = pd.DataFrame({"Date": dates, "Temp": temps, "Risk": risks})

# # -------------------------
# # اخترت عدد النقاط اللي نعرضها كل تحديث
# # -------------------------
# if "counter" not in st.session_state:
#     st.session_state.counter = 0

# max_points = len(df)
# display_count = st.session_state.counter + 1

# live_df = df.iloc[:display_count]

# # -------------------------
# # المنحنى الحي
# # -------------------------
# st.subheader("📈 Live Pump Temperature")
# chart = st.line_chart(live_df.set_index("Date")["Temp"])

# # -------------------------
# # الحالة الحالية
# # -------------------------
# current = live_df.iloc[-1]
# temp_now = current["Temp"]
# risk_now = current["Risk"]

# status_placeholder = st.empty()
# audio_placeholder = st.empty()

# if risk_now == "Critical":
#     status_placeholder.error(f"🚨 CRITICAL! Temp = {temp_now} °C")
#     audio_placeholder.markdown("""
#     <audio autoplay>
#       <source src="file:///C:/Users/LENOVO/Desktop/dashboard/critical.mp3" type="audio/mpeg">
#     </audio>
#     """, unsafe_allow_html=True)
# elif risk_now == "Warning":
#     status_placeholder.warning(f"⚠️ WARNING Temp = {temp_now} °C")
#     audio_placeholder.markdown("""
#     <audio autoplay>
#       <source src="file:///C:/Users/LENOVO/Desktop/dashboard/warning.mp3" type="audio/mpeg">
#     </audio>
#     """, unsafe_allow_html=True)
# else:
#     status_placeholder.success(f"✅ Normal Temp = {temp_now} °C")

# # -------------------------
# # تحديث العداد لإظهار النقطة التالية
# # -------------------------
# if display_count < max_points:
#     st.session_state.counter += 1
#     st.experimental_rerun()



# import streamlit as st
# import pandas as pd
# import numpy as np
# from sklearn.linear_model import LinearRegression
# import matplotlib.pyplot as plt

# st.set_page_config(page_title="Pump Temperature Dashboard", layout="wide")
# st.title("🔥 Pump Temperature Live Dashboard")

# # -------------------------
# # إنشاء بيانات 2024
# # -------------------------
# dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
# temps = []
# for d in dates:
#     day = d.day
#     base = np.random.uniform(38, 50)
#     if 12 <= day <= 18:
#         temp = base + (day - 11) * np.random.uniform(3, 5)
#     elif 19 <= day <= 25:
#         temp = base + (25 - day) * np.random.uniform(2, 4)
#     else:
#         temp = base
#     temps.append(round(temp, 2))

# df = pd.DataFrame({"Date": dates, "PumpTemperature": temps})

# # -------------------------
# # تصنيف الخطورة
# # -------------------------
# def risk_level(t):
#     if t < 55:
#         return "Normal"
#     elif t < 70:
#         return "Warning"
#     else:
#         return "Critical"

# df["Risk"] = df["PumpTemperature"].apply(risk_level)

# # -------------------------
# # مؤشرات سريعة
# # -------------------------
# col1, col2, col3 = st.columns(3)
# col1.metric("Max Temp (°C)", round(df["PumpTemperature"].max(),2))
# col2.metric("Critical Days", (df["Risk"]=="Critical").sum())
# col3.metric("Warning Days", (df["Risk"]=="Warning").sum())

# # -------------------------
# # إعداد Live Chart مع session_state
# # -------------------------
# if "counter" not in st.session_state:
#     st.session_state.counter = 0

# display_count = st.session_state.counter + 1
# live_df = df.iloc[:display_count]

# st.subheader("📈 Live Pump Temperature")
# chart_placeholder = st.empty()
# chart = chart_placeholder.line_chart(live_df.set_index("Date")["PumpTemperature"])

# # -------------------------
# # الحالة الحالية والصوت
# # -------------------------
# status_placeholder = st.empty()
# audio_placeholder = st.empty()

# current = live_df.iloc[-1]
# temp_now = current["PumpTemperature"]
# risk_now = current["Risk"]

# if risk_now == "Critical":
#     status_placeholder.error(f"🚨 CRITICAL! Temp = {temp_now} °C")
#     audio_placeholder.markdown(f"""
#     <audio autoplay>
#       <source src="file:///C:/Users/LENOVO/Desktop/dashboard/critical.mp3" type="audio/mpeg">
#     </audio>
#     """, unsafe_allow_html=True)
# elif risk_now == "Warning":
#     status_placeholder.warning(f"⚠️ WARNING Temp = {temp_now} °C")
#     audio_placeholder.markdown(f"""
#     <audio autoplay>
#       <source src="file:///C:/Users/LENOVO/Desktop/dashboard/warning.mp3" type="audio/mpeg">
#     </audio>
#     """, unsafe_allow_html=True)
# else:
#     status_placeholder.success(f"✅ Normal Temp = {temp_now} °C")

# # -------------------------
# # تحذير مبكر
# # -------------------------
# df["TempDiff"] = df["PumpTemperature"].diff()
# df["EarlyWarning"] = (df["TempDiff"]>2) & (df["TempDiff"].shift(1)>2) & (df["TempDiff"].shift(2)>2)

# st.subheader("🚨 Early Warning Days")
# st.dataframe(df[df["EarlyWarning"]==True][["Date","PumpTemperature"]])

# # -------------------------
# # التنبؤ
# # -------------------------
# st.subheader("🔮 Temperature Prediction")
# df["DayIndex"] = range(len(df))
# X = df[["DayIndex"]]
# y = df["PumpTemperature"]
# model = LinearRegression()
# model.fit(X,y)
# df["PredictedTemp"] = model.predict(X)

# fig, ax = plt.subplots(figsize=(12,4))
# ax.plot(df["Date"], df["PumpTemperature"], label="Actual")
# ax.plot(df["Date"], df["PredictedTemp"], linestyle="--", label="Predicted")
# ax.legend()
# st.pyplot(fig)

# # -------------------------
# # جدول البيانات
# # -------------------------
# st.subheader("📋 Data Preview")
# st.dataframe(df.head(30))

# # -------------------------
# # تحديث session_state لإظهار النقطة التالية مع add_rows
# # -------------------------
# if display_count < len(df):
#     next_row = df.iloc[display_count:display_count+1]
#     chart.add_rows(next_row.set_index("Date")["PumpTemperature"])
#     st.session_state.counter += 1
#     st.experimental_rerun()
# import streamlit as st
# import pandas as pd
# import numpy as np
# from sklearn.linear_model import LinearRegression
# import matplotlib.pyplot as plt

# st.set_page_config(page_title="Pump Temperature Dashboard", layout="wide")
# st.title("🔥 Pump Temperature Live Dashboard")

# # -------------------------
# # إنشاء بيانات 2024
# # -------------------------
# dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
# temps = []
# for d in dates:
#     day = d.day
#     base = np.random.uniform(38, 50)
#     if 12 <= day <= 18:
#         temp = base + (day - 11) * np.random.uniform(3, 5)
#     elif 19 <= day <= 25:
#         temp = base + (25 - day) * np.random.uniform(2, 4)
#     else:
#         temp = base
#     temps.append(round(temp, 2))

# df = pd.DataFrame({"Date": dates, "PumpTemperature": temps})

# # -------------------------
# # تصنيف الخطورة
# # -------------------------
# def risk_level(t):
#     if t < 55:
#         return "Normal"
#     elif t < 70:
#         return "Warning"
#     else:
#         return "Critical"

# df["Risk"] = df["PumpTemperature"].apply(risk_level)

# # -------------------------
# # مؤشرات سريعة
# # -------------------------
# col1, col2, col3 = st.columns(3)
# col1.metric("Max Temp (°C)", round(df["PumpTemperature"].max(),2))
# col2.metric("Critical Days", (df["Risk"]=="Critical").sum())
# col3.metric("Warning Days", (df["Risk"]=="Warning").sum())

# # -------------------------
# # Live Chart بدون add_rows
# # -------------------------
# if "counter" not in st.session_state:
#     st.session_state.counter = 0

# display_count = st.session_state.counter + 1
# live_df = df.iloc[:display_count]

# st.subheader("📈 Live Pump Temperature")
# chart_placeholder = st.empty()
# chart_placeholder.line_chart(live_df.set_index("Date")["PumpTemperature"])

# # -------------------------
# # الحالة الحالية والصوت
# # -------------------------
# status_placeholder = st.empty()
# audio_placeholder = st.empty()

# current = live_df.iloc[-1]
# temp_now = current["PumpTemperature"]
# risk_now = current["Risk"]

# if risk_now == "Critical":
#     status_placeholder.error(f"🚨 CRITICAL! Temp = {temp_now} °C")
#     audio_placeholder.markdown(f"""
#     <audio autoplay>
#       <source src="file:///C:/Users/LENOVO/Desktop/dashboard/critical.mp3" type="audio/mpeg">
#     </audio>
#     """, unsafe_allow_html=True)
# elif risk_now == "Warning":
#     status_placeholder.warning(f"⚠️ WARNING Temp = {temp_now} °C")
#     audio_placeholder.markdown(f"""
#     <audio autoplay>
#       <source src="file:///C:/Users/LENOVO/Desktop/dashboard/warning.mp3" type="audio/mpeg">
#     </audio>
#     """, unsafe_allow_html=True)
# else:
#     status_placeholder.success(f"✅ Normal Temp = {temp_now} °C")

# # -------------------------
# # تحذير مبكر
# # -------------------------
# df["TempDiff"] = df["PumpTemperature"].diff()
# df["EarlyWarning"] = (df["TempDiff"]>2) & (df["TempDiff"].shift(1)>2) & (df["TempDiff"].shift(2)>2)

# st.subheader("🚨 Early Warning Days")
# st.dataframe(df[df["EarlyWarning"]==True][["Date","PumpTemperature"]])

# # -------------------------
# # التنبؤ
# # -------------------------
# st.subheader("🔮 Temperature Prediction")
# df["DayIndex"] = range(len(df))
# X = df[["DayIndex"]]
# y = df["PumpTemperature"]
# model = LinearRegression()
# model.fit(X,y)
# df["PredictedTemp"] = model.predict(X)

# fig, ax = plt.subplots(figsize=(12,4))
# ax.plot(df["Date"], df["PumpTemperature"], label="Actual")
# ax.plot(df["Date"], df["PredictedTemp"], linestyle="--", label="Predicted")
# ax.legend()
# st.pyplot(fig)

# # -------------------------
# # جدول البيانات
# # -------------------------
# st.subheader("📋 Data Preview")
# st.dataframe(df.head(30))

# # -------------------------
# # تحديث session_state لإظهار النقطة التالية
# from streamlit_autorefresh import st_autorefresh

# # تحديث تلقائي كل 500 مللي ثانية (0.5 ثانية)
# count = st_autorefresh(interval=500, limit=None, key="live_counter")

# # حددي أي نقطة نعرضها بناءً على counter
# display_count = min(count+1, len(df))
# live_df = df.iloc[:display_count]

# # ارسم المنحنى
# chart_placeholder = st.empty()
# chart_placeholder.line_chart(live_df.set_index("Date")["PumpTemperature"])

# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import time

# st.set_page_config(page_title="Pump Temperature Live Simulation", layout="wide")
# st.title("🔥 Pump Temperature Live Simulation Inside Plot")

# # -------------------------
# # إنشاء بيانات 2024
# # -------------------------
# dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
# temps = []
# for d in dates:
#     day = d.day
#     base = np.random.uniform(38, 50)
#     if 12 <= day <= 18:
#         temp = base + (day - 11) * np.random.uniform(3, 5)
#     elif 19 <= day <= 25:
#         temp = base + (25 - day) * np.random.uniform(2, 4)
#     else:
#         temp = base
#     temps.append(round(temp, 2))

# df = pd.DataFrame({"Date": dates, "PumpTemperature": temps})

# # -------------------------
# # تصنيف الخطورة
# # -------------------------
# def risk_level(t):
#     if t < 55:
#         return "Normal"
#     elif t < 70:
#         return "Warning"
#     else:
#         return "Critical"

# df["Risk"] = df["PumpTemperature"].apply(risk_level)

# # -------------------------
# # Placeholders
# # -------------------------
# chart_placeholder = st.empty()
# status_placeholder = st.empty()
# audio_placeholder = st.empty()

# # -------------------------
# # Live Plot
# # -------------------------
# fig, ax = plt.subplots(figsize=(12,4))
# ax.set_xlabel("Date")
# ax.set_ylabel("Temperature °C")
# ax.set_title("Pump Temperature Live Monitoring")

# x_vals = []
# y_vals = []

# for i in range(len(df)):
#     # إضافة النقطة الجديدة
#     x_vals.append(df["Date"].iloc[i])
#     y_vals.append(df["PumpTemperature"].iloc[i])
    
#     ax.clear()
#     ax.plot(x_vals, y_vals, color='blue', marker='o')
#     ax.axhline(55, color='orange', linestyle='--', label='Warning Threshold')
#     ax.axhline(70, color='red', linestyle='--', label='Critical Threshold')
#     ax.set_xlabel("Date")
#     ax.set_ylabel("Temperature °C")
#     ax.set_title("Pump Temperature Live Monitoring")
#     ax.legend()
    
#     chart_placeholder.pyplot(fig)
    
#     # حالة المضخة والصوت
#     temp_now = df["PumpTemperature"].iloc[i]
#     risk_now = df["Risk"].iloc[i]
    
#     if risk_now == "Critical":
#         status_placeholder.error(f"🚨 CRITICAL! Temp = {temp_now} °C")
#         audio_placeholder.markdown(f"""
#         <audio autoplay>
#           <source src="file:///C:/Users/LENOVO/Desktop/dashboard/critical.mp3" type="audio/mpeg">
#         </audio>
#         """, unsafe_allow_html=True)
#     elif risk_now == "Warning":
#         status_placeholder.warning(f"⚠️ WARNING Temp = {temp_now} °C")
#         audio_placeholder.markdown(f"""
#         <audio autoplay>
#           <source src="file:///C:/Users/LENOVO/Desktop/dashboard/warning.mp3" type="audio/mpeg">
#         </audio>
#         """, unsafe_allow_html=True)
#     else:
#         status_placeholder.success(f"✅ Normal Temp = {temp_now} °C")
    
#     time.sleep(0.3)  # سرعة الحركة، ممكن تعديلها
# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import time

# st.set_page_config(page_title="Pump Simulation", layout="wide")
# st.title("🔥 Pump Temperature Live Simulation")

# # ---------- البيانات ----------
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

# # ---------- مؤشرات Placeholders ----------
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
    
#     # الحالة
#     temp_now = df["PumpTemperature"].iloc[i]
#     risk_now = df["Risk"].iloc[i]
    
#     if risk_now=="Critical":
#         status_ph.error(f"🚨 CRITICAL! Temp = {temp_now} °C")
#         audio_ph.audio(r"C:/Users/LENOVO/Desktop/dashboard/critical.mp3", start_time=0)
#     elif risk_now=="Warning":
#         status_ph.warning(f"⚠️ WARNING Temp = {temp_now} °C")
#         audio_ph.audio(r"C:/Users/LENOVO/Desktop/dashboard/warning.mp3", start_time=0)
#     else:
#         status_ph.success(f"✅ Normal Temp = {temp_now} °C")
    
#     # تحديث KPIs
#     kpi1_ph.metric("Max Temp", round(max(y_vals),2))
#     kpi2_ph.metric("Critical Days", sum(df["Risk"][:i+1]=="Critical"))
#     kpi3_ph.metric("Warning Days", sum(df["Risk"][:i+1]=="Warning"))
    
#     time.sleep(0.3)

# # ---------- التنبؤ ----------
# st.subheader("🔮 Temperature Prediction")
# df["DayIndex"]=range(len(df))
# from sklearn.linear_model import LinearRegression
# X=df[["DayIndex"]]
# y=df["PumpTemperature"]
# model=LinearRegression()
# model.fit(X,y)
# df["PredictedTemp"]=model.predict(X)

# fig2, ax2 = plt.subplots(figsize=(12,4))
# ax2.plot(df["Date"],df["PumpTemperature"],label="Actual")
# ax2.plot(df["Date"],df["PredictedTemp"],linestyle="--",label="Predicted")
# ax2.legend()
# st.pyplot(fig2)

# # ---------- جدول البيانات ----------
# st.subheader("📋 Data Preview")
# st.dataframe(df.head(30))
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import time
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="Pump Temperature Simulator", layout="wide")
st.title("🔥 Pump Temperature Live Simulation with Smart Alerts & Analysis")

# ---------- إنشاء البيانات ----------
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

prev_risk = "Normal"  # لتشغيل الصوت عند التغيير فقط

# ---------- Loop Live ----------
for i in range(len(df)):
    x_vals.append(df["Date"].iloc[i])
    y_vals.append(df["PumpTemperature"].iloc[i])
    
    ax.clear()
    ax.plot(x_vals, y_vals, color='blue', marker='o')
    ax.axhline(55,color='orange',linestyle='--',label='Warning')
    ax.axhline(70,color='red',linestyle='--',label='Critical')
    ax.legend()
    chart_ph.pyplot(fig)
    
    # الحالة الحالية
    temp_now = df["PumpTemperature"].iloc[i]
    risk_now = df["Risk"].iloc[i]
    
    # تشغيل الصوت عند تغيير الحالة فقط
    if risk_now != prev_risk:
        if risk_now=="Critical":
            status_ph.error(f"🚨 CRITICAL! Temp = {temp_now} °C")
            audio_ph.audio(r"C:/Users/LENOVO/Desktop/dashboard/critical.mp3", start_time=0)
        elif risk_now=="Warning":
            status_ph.warning(f"⚠️ WARNING Temp = {temp_now} °C")
            audio_ph.audio(r"C:/Users/LENOVO/Desktop/dashboard/warning.mp3", start_time=0)
        else:
            status_ph.success(f"✅ Normal Temp = {temp_now} °C")
            audio_ph.empty()  # ايقاف الصوت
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
    
    time.sleep(0.2)  # سرعة المحاكاة

# ---------- تحليل البيانات ----------
st.subheader("📋 Data Analysis")
st.dataframe(df)

# ---------- التنبؤ ----------
st.subheader("🔮 Temperature Prediction")
df["DayIndex"]=range(len(df))
X=df[["DayIndex"]]
y=df["PumpTemperature"]
model=LinearRegression()
model.fit(X,y)
df["PredictedTemp"]=model.predict(X)

# رسم التنبؤ
fig2, ax2 = plt.subplots(figsize=(12,4))
ax2.plot(df["Date"],df["PumpTemperature"],label="Actual Temp")
ax2.plot(df["Date"],df["PredictedTemp"],linestyle="--",color='green',label="Predicted Temp")
ax2.axhline(55,color='orange',linestyle='--',label='Warning Threshold')
ax2.axhline(70,color='red',linestyle='--',label='Critical Threshold')
ax2.legend()
st.pyplot(fig2)

# جدول التنبؤ
st.subheader("📊 Predicted Temperature Table")
st.dataframe(df[["Date","PumpTemperature","PredictedTemp","Risk"]])
