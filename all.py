# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import time

# # -------------------------
# # إعداد الصفحة
# # -------------------------
# st.set_page_config(page_title="Live Pump Monitoring", layout="wide")
# st.title("🚰 Live Pump Condition Monitoring Dashboard")

# # -------------------------
# # إنشاء البيانات
# # -------------------------
# dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")

# data = []
# for d in dates:
#     day = d.day

#     temp = np.random.uniform(38, 48)
#     pressure = np.random.uniform(2.5, 3.5)
#     flow = np.random.uniform(45, 60)
#     energy = np.random.uniform(8, 11)

#     if 12 <= day <= 18:
#         temp += np.random.uniform(8, 15)
#         pressure += np.random.uniform(1.5, 2.5)
#         flow -= np.random.uniform(10, 20)
#         energy += np.random.uniform(3, 5)

#     data.append([d, temp, pressure, flow, energy])

# df = pd.DataFrame(
#     data,
#     columns=["Date", "Temperature", "Pressure", "Flow", "Energy"]
# )

# # -------------------------
# # زر التشغيل
# # -------------------------
# start = st.button("▶️ Start Live Monitoring")

# # -------------------------
# # إنشاء التخطيط مرة وحدة
# # -------------------------
# col1, col2 = st.columns(2)
# col3, col4 = st.columns(2)

# temp_plot = col1.empty()
# press_plot = col2.empty()
# flow_plot = col3.empty()
# energy_plot = col4.empty()

# status_box = st.empty()

# # -------------------------
# # التشغيل اللايف
# # -------------------------
# if start:
#     live_df = pd.DataFrame(columns=df.columns)

#     for i in range(len(df)):
#         live_df = pd.concat([live_df, df.iloc[i:i+1]])

#         # 🌡️ Temperature
#         fig, ax = plt.subplots()
#         ax.plot(live_df["Date"], live_df["Temperature"], color="red")
#         ax.axhline(70, linestyle="--", color="darkred")
#         ax.set_title("Temperature (°C)")
#         temp_plot.pyplot(fig)
#         plt.close(fig)

#         # ⚙️ Pressure
#         fig, ax = plt.subplots()
#         ax.plot(live_df["Date"], live_df["Pressure"], color="blue")
#         ax.set_title("Pressure (bar)")
#         press_plot.pyplot(fig)
#         plt.close(fig)

#         # 💧 Flow
#         fig, ax = plt.subplots()
#         ax.plot(live_df["Date"], live_df["Flow"], color="green")
#         ax.set_title("Flow Rate (m³/h)")
#         flow_plot.pyplot(fig)
#         plt.close(fig)

#         # ⚡ Energy
#         fig, ax = plt.subplots()
#         ax.plot(live_df["Date"], live_df["Energy"], color="purple")
#         ax.set_title("Energy Consumption (kW)")
#         energy_plot.pyplot(fig)
#         plt.close(fig)

#         # -------------------------
#         # حالة المضخة
#         # -------------------------
#         t = live_df.iloc[-1]["Temperature"]

#         if t >= 70:
#             status_box.error(f"🚨 CRITICAL — Temp = {t:.1f} °C")
#         elif t >= 55:
#             status_box.warning(f"⚠️ WARNING — Temp = {t:.1f} °C")
#         else:
#             status_box.success(f"✅ NORMAL — Temp = {t:.1f} °C")

#         time.sleep(0.3)


# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import time
# from sklearn.linear_model import LinearRegression

# # -------------------------
# # إعداد الصفحة
# # -------------------------
# st.set_page_config(page_title="Live Pump Monitoring", layout="wide")
# st.title("🚰 Live Pump Condition Monitoring Dashboard")

# # -------------------------
# # إنشاء البيانات
# # -------------------------
# dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")

# data = []
# for d in dates:
#     day = d.day

#     temp = np.random.uniform(38, 48)
#     pressure = np.random.uniform(2.5, 3.5)
#     flow = np.random.uniform(45, 60)
#     energy = np.random.uniform(8, 11)

#     if 12 <= day <= 18:
#         temp += np.random.uniform(8, 15)
#         pressure += np.random.uniform(1.5, 2.5)
#         flow -= np.random.uniform(10, 20)
#         energy += np.random.uniform(3, 5)

#     data.append([d, temp, pressure, flow, energy])

# df = pd.DataFrame(
#     data,
#     columns=["Date", "Temperature", "Pressure", "Flow", "Energy"]
# )

# # -------------------------
# # زر التشغيل
# # -------------------------
# start = st.button("▶️ Start Live Monitoring")

# # -------------------------
# # التخطيط
# # -------------------------
# col1, col2 = st.columns(2)
# col3, col4 = st.columns(2)

# temp_plot = col1.empty()
# press_plot = col2.empty()
# flow_plot = col3.empty()
# energy_plot = col4.empty()

# status_box = st.empty()

# st.markdown("---")
# st.subheader("📊 Live Data Analysis")
# analysis_table = st.empty()

# st.subheader("🔮 Predictive Warning Table")
# prediction_table = st.empty()

# # -------------------------
# # التشغيل اللايف
# # -------------------------
# if start:
#     live_df = pd.DataFrame(columns=df.columns)

#     for i in range(len(df)):
#         live_df = pd.concat([live_df, df.iloc[i:i+1]])

#         # ---------- الرسومات ----------
#         fig, ax = plt.subplots()
#         ax.plot(live_df["Date"], live_df["Temperature"], color="red")
#         ax.axhline(70, linestyle="--", color="darkred")
#         ax.axhline(55, linestyle="--", color="orange")
#         ax.set_title("Temperature (°C)")
#         temp_plot.pyplot(fig)
#         plt.close(fig)

#         fig, ax = plt.subplots()
#         ax.plot(live_df["Date"], live_df["Pressure"], color="blue")
#         ax.set_title("Pressure (bar)")
#         press_plot.pyplot(fig)
#         plt.close(fig)

#         fig, ax = plt.subplots()
#         ax.plot(live_df["Date"], live_df["Flow"], color="green")
#         ax.set_title("Flow Rate (m³/h)")
#         flow_plot.pyplot(fig)
#         plt.close(fig)

#         fig, ax = plt.subplots()
#         ax.plot(live_df["Date"], live_df["Energy"], color="purple")
#         ax.set_title("Energy Consumption (kW)")
#         energy_plot.pyplot(fig)
#         plt.close(fig)

#         # ---------- الحالة الحالية ----------
#         t = live_df.iloc[-1]["Temperature"]

#         if t >= 70:
#             status_box.error(f"🚨 CRITICAL — Temp = {t:.1f} °C")
#         elif t >= 55:
#             status_box.warning(f"⚠️ WARNING — Temp = {t:.1f} °C")
#         else:
#             status_box.success(f"✅ NORMAL — Temp = {t:.1f} °C")

#         # ---------- جدول التحليل ----------
#         analysis_df = pd.DataFrame({
#             "Metric": ["Current", "Average", "Maximum"],
#             "Temperature (°C)": [
#                 round(live_df["Temperature"].iloc[-1], 2),
#                 round(live_df["Temperature"].mean(), 2),
#                 round(live_df["Temperature"].max(), 2)
#             ],
#             "Pressure (bar)": [
#                 round(live_df["Pressure"].iloc[-1], 2),
#                 round(live_df["Pressure"].mean(), 2),
#                 round(live_df["Pressure"].max(), 2)
#             ],
#             "Flow (m³/h)": [
#                 round(live_df["Flow"].iloc[-1], 2),
#                 round(live_df["Flow"].mean(), 2),
#                 round(live_df["Flow"].min(), 2)
#             ],
#             "Energy (kW)": [
#                 round(live_df["Energy"].iloc[-1], 2),
#                 round(live_df["Energy"].mean(), 2),
#                 round(live_df["Energy"].max(), 2)
#             ],
#         })

#         analysis_table.dataframe(analysis_df, use_container_width=True)

#         # ---------- التنبؤ ----------
#         prediction = "Normal"
#         risk = "Low"

#         if len(live_df) >= 7:
#             X = np.arange(len(live_df)).reshape(-1, 1)
#             y = live_df["Temperature"].values

#             model = LinearRegression()
#             model.fit(X, y)
#             slope = model.coef_[0]

#             future_temp = model.predict([[len(live_df) + 5]])[0]

#             if future_temp >= 70 or slope > 0.15:
#                 prediction = "Critical Expected"
#                 risk = "High"
#             elif future_temp >= 55 or slope > 0.08:
#                 prediction = "Warning Expected"
#                 risk = "Medium"

#         pred_df = pd.DataFrame({
#             "Prediction Horizon": ["Next Days"],
#             "Expected Status": [prediction],
#             "Risk Level": [risk]
#         })

#         prediction_table.dataframe(pred_df, use_container_width=True)

#         time.sleep(0.3)
# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import time
# from sklearn.linear_model import LinearRegression

# # -------------------------
# # إعداد الصفحة
# # -------------------------
# st.set_page_config(page_title="Live Pump Monitoring", layout="wide")
# st.title("🚰 Live Pump Condition Monitoring Dashboard")

# # -------------------------
# # إنشاء البيانات تجريبي
# # -------------------------
# dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
# data = []
# for d in dates:
#     day = d.day
#     temp = np.random.uniform(38, 48)
#     pressure = np.random.uniform(2.5, 3.5)
#     flow = np.random.uniform(45, 60)
#     energy = np.random.uniform(8, 11)
#     if 12 <= day <= 18:
#         temp += np.random.uniform(8, 15)
#         pressure += np.random.uniform(1.5, 2.5)
#         flow -= np.random.uniform(10, 20)
#         energy += np.random.uniform(3, 5)
#     data.append([d, temp, pressure, flow, energy])
# df = pd.DataFrame(data, columns=["Date", "Temperature", "Pressure", "Flow", "Energy"])

# # -------------------------
# # حدود الإنذار لكل عامل
# # -------------------------
# thresholds = {
#     'Temperature': {'Warning': 55, 'Danger': 70},
#     'Pressure': {'Warning': 5, 'Danger': 7},
#     'Flow': {'Warning': 40, 'Danger': 30},
#     'Energy': {'Warning': 12, 'Danger': 15}
# }

# # -------------------------
# # زر التشغيل
# # -------------------------
# start = st.button("▶️ Start Live Monitoring")

# # -------------------------
# # تخطيط الأعمدة
# # -------------------------
# cols = st.columns(4)
# plots = {}
# for i, factor in enumerate(['Temperature','Pressure','Flow','Energy']):
#     plots[factor] = cols[i].empty()

# status_box = st.empty()
# st.markdown("---")
# st.subheader("📊 Live Data Analysis")
# analysis_table = st.empty()

# st.subheader("🔮 Predictive Warning Table")
# prediction_table = st.empty()

# # -------------------------
# # التشغيل اللايف
# # -------------------------
# if start:
#     live_df = pd.DataFrame(columns=df.columns)

#     for i in range(len(df)):
#         live_df = pd.concat([live_df, df.iloc[i:i+1]])

#         for factor in ['Temperature','Pressure','Flow','Energy']:
#             fig, ax = plt.subplots(figsize=(4,3))
#             ax.plot(live_df["Date"], live_df[factor], color="blue")

#             # تلوين المناطق حسب الحالة
#             w = thresholds[factor]['Warning']
#             d = thresholds[factor]['Danger']
#             ax.fill_between(live_df["Date"], live_df[factor], w, where=(live_df[factor]<=w),
#                             color='green', alpha=0.2)
#             ax.fill_between(live_df["Date"], w, d, where=(live_df[factor]>w) & (live_df[factor]<=d),
#                             color='yellow', alpha=0.2)
#             ax.fill_between(live_df["Date"], d, live_df[factor].max(), where=(live_df[factor]>d),
#                             color='red', alpha=0.2)

#             ax.set_title(factor)
#             plots[factor].pyplot(fig)
#             plt.close(fig)

#         # ---------- الحالة الحالية ----------
#         latest_status = []
#         for factor in ['Temperature','Pressure','Flow','Energy']:
#             val = live_df[factor].iloc[-1]
#             w = thresholds[factor]['Warning']
#             d = thresholds[factor]['Danger']
#             if val > d:
#                 latest_status.append(f"{factor}: 🚨 CRITICAL ({val:.1f})")
#             elif val > w:
#                 latest_status.append(f"{factor}: ⚠️ WARNING ({val:.1f})")
#             else:
#                 latest_status.append(f"{factor}: ✅ NORMAL ({val:.1f})")
#         status_box.text("\n".join(latest_status))

#         # ---------- جدول التحليل ----------
#         analysis_df = pd.DataFrame({
#             "Metric": ["Current", "Average", "Maximum"],
#             "Temperature (°C)": [
#                 round(live_df["Temperature"].iloc[-1], 2),
#                 round(live_df["Temperature"].mean(), 2),
#                 round(live_df["Temperature"].max(), 2)
#             ],
#             "Pressure (bar)": [
#                 round(live_df["Pressure"].iloc[-1], 2),
#                 round(live_df["Pressure"].mean(), 2),
#                 round(live_df["Pressure"].max(), 2)
#             ],
#             "Flow (m³/h)": [
#                 round(live_df["Flow"].iloc[-1], 2),
#                 round(live_df["Flow"].mean(), 2),
#                 round(live_df["Flow"].min(), 2)
#             ],
#             "Energy (kW)": [
#                 round(live_df["Energy"].iloc[-1], 2),
#                 round(live_df["Energy"].mean(), 2),
#                 round(live_df["Energy"].max(), 2)
#             ],
#         })
#         analysis_table.dataframe(analysis_df, use_container_width=True)

#         # ---------- التنبؤ ----------
#         prediction = "Normal"
#         risk = "Low"
#         if len(live_df) >= 7:
#             X = np.arange(len(live_df)).reshape(-1, 1)
#             y = live_df["Temperature"].values
#             model = LinearRegression()
#             model.fit(X, y)
#             slope = model.coef_[0]
#             future_temp = model.predict([[len(live_df) + 5]])[0]
#             if future_temp >= 70 or slope > 0.15:
#                 prediction = "Critical Expected"
#                 risk = "High"
#             elif future_temp >= 55 or slope > 0.08:
#                 prediction = "Warning Expected"
#                 risk = "Medium"
#         pred_df = pd.DataFrame({
#             "Prediction Horizon": ["Next Days"],
#             "Expected Status": [prediction],
#             "Risk Level": [risk]
#         })
#         prediction_table.dataframe(pred_df, use_container_width=True)
#         time.sleep(0.3)




# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# from sklearn.linear_model import LinearRegression

# st.set_page_config(page_title="Live Pump Monitoring", layout="wide")
# st.title("🚰 Live Pump Condition Monitoring Dashboard")

# # -------------------------
# # إنشاء بيانات تجريبية
# # -------------------------
# dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
# data = []
# for d in dates:
#     day = d.day
#     temp = np.random.uniform(38, 48)
#     pressure = np.random.uniform(2.5, 3.5)
#     flow = np.random.uniform(45, 60)
#     energy = np.random.uniform(8, 11)
#     if 12 <= day <= 18:
#         temp += np.random.uniform(8, 15)
#         pressure += np.random.uniform(1.5, 2.5)
#         flow -= np.random.uniform(10, 20)
#         energy += np.random.uniform(3, 5)
#     data.append([d, temp, pressure, flow, energy])
# df = pd.DataFrame(data, columns=["Date", "Temperature", "Pressure", "Flow", "Energy"])

# # -------------------------
# # حدود الإنذار لكل عامل
# # -------------------------
# thresholds = {
#     'Temperature': {'Warning': 55, 'Danger': 70, 'color': 'red'},
#     'Pressure': {'Warning': 5, 'Danger': 7, 'color': 'blue'},
#     'Flow': {'Warning': 40, 'Danger': 30, 'color': 'green'},
#     'Energy': {'Warning': 12, 'Danger': 15, 'color': 'purple'}
# }

# # -------------------------
# # زر التشغيل
# # -------------------------
# start = st.button("▶️ Start Live Monitoring")

# if start:
#     live_df = df.copy()  # استخدم كل البيانات دفعة واحدة
    
#     # ---------- الرسومات ----------
#     st.markdown("### 📈 Pump Factors Graphs")
#     fig, axs = plt.subplots(2, 2, figsize=(14,10))
#     axs = axs.flatten()
    
#     statuses = {}
    
#     for idx, factor in enumerate(['Temperature','Pressure','Flow','Energy']):
#         w = thresholds[factor]['Warning']
#         d = thresholds[factor]['Danger']
#         color = thresholds[factor]['color']
        
#         axs[idx].plot(live_df["Date"], live_df[factor], color=color, label=factor)
#         axs[idx].axhline(w, linestyle='--', color='orange', label='Warning')
#         axs[idx].axhline(d, linestyle='--', color='red', label='Danger')
#         axs[idx].set_title(factor)
#         axs[idx].legend()
        
#         # الحالة الحالية لكل عامل
#         val = live_df[factor].iloc[-1]
#         if val > d:
#             statuses[factor] = "CRITICAL"
#         elif val > w:
#             statuses[factor] = "WARNING"
#         else:
#             statuses[factor] = "NORMAL"
    
#     st.pyplot(fig)
    
#     # عرض الحالات لكل عامل
#     st.markdown("### ⚠️ Current Status")
#     status_text = " | ".join([f"{k}: {v}" for k,v in statuses.items()])
#     st.write(status_text)
    
#     # ---------- جدول تحليل موحد ----------
#     analysis_df = pd.DataFrame({
#         "Metric": ["Current", "Average", "Maximum", "Minimum"]
#     })
#     for factor in ['Temperature','Pressure','Flow','Energy']:
#         analysis_df[factor] = [
#             round(live_df[factor].iloc[-1],2),
#             round(live_df[factor].mean(),2),
#             round(live_df[factor].max(),2),
#             round(live_df[factor].min(),2)
#         ]
#     st.markdown("### 📊 Unified Data Analysis Table")
#     st.dataframe(analysis_df, use_container_width=True)
    
#     # ---------- جدول التنبؤ الموحد ----------
#     predictions = []
#     risks = []
#     for factor in ['Temperature','Pressure','Flow','Energy']:
#         pred = "Normal"
#         risk = "Low"
#         if len(live_df) >= 7:
#             X = np.arange(len(live_df)).reshape(-1,1)
#             y = live_df[factor].values
#             model = LinearRegression()
#             model.fit(X, y)
#             slope = model.coef_[0]
#             future_val = model.predict([[len(live_df)+5]])[0]
            
#             w = thresholds[factor]['Warning']
#             d = thresholds[factor]['Danger']
#             if future_val > d or slope>0.15:
#                 pred = "Critical Expected"
#                 risk = "High"
#             elif future_val > w or slope>0.08:
#                 pred = "Warning Expected"
#                 risk = "Medium"
#         predictions.append(pred)
#         risks.append(risk)
    
#     pred_df = pd.DataFrame({
#         "Factor": ['Temperature','Pressure','Flow','Energy'],
#         "Prediction": predictions,
#         "Risk Level": risks
#     })
#     st.markdown("### 🔮 Unified Predictive Table")
#     st.dataframe(pred_df, use_container_width=True)
# 33333333333333333333333333333333333333333333333333333333333333333
# بدون توصية 
# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import time
# from sklearn.linear_model import LinearRegression

# st.set_page_config(page_title="Live Pump Monitoring", layout="wide")
# st.title("🚰 Live Pump Condition Monitoring Dashboard")

# # -------------------------
# # إنشاء بيانات تجريبية
# # -------------------------
# dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
# data = []
# for d in dates:
#     day = d.day
#     temp = np.random.uniform(38, 48)
#     pressure = np.random.uniform(2.5, 3.5)
#     flow = np.random.uniform(45, 60)
#     energy = np.random.uniform(8, 11)
#     if 12 <= day <= 18:
#         temp += np.random.uniform(8, 15)
#         pressure += np.random.uniform(1.5, 2.5)
#         flow -= np.random.uniform(10, 20)
#         energy += np.random.uniform(3, 5)
#     data.append([d, temp, pressure, flow, energy])
# df = pd.DataFrame(data, columns=["Date", "Temperature", "Pressure", "Flow", "Energy"])

# # -------------------------
# # حدود الإنذار لكل عامل
# # -------------------------
# thresholds = {
#     'Temperature': {'Warning': 55, 'Danger': 70, 'color': 'red'},
#     'Pressure': {'Warning': 5, 'Danger': 7, 'color': 'blue'},
#     'Flow': {'Warning': 40, 'Danger': 30, 'color': 'green'},
#     'Energy': {'Warning': 12, 'Danger': 15, 'color': 'purple'}
# }

# # -------------------------
# # زر التشغيل
# # -------------------------
# start = st.button("▶️ Start Live Monitoring")

# if start:
#     live_df = pd.DataFrame(columns=df.columns)
    
#     # أماكن وضع الرسومات والجداول
#     graph_placeholder = st.empty()
#     status_placeholder = st.empty()
#     analysis_placeholder = st.empty()
#     prediction_placeholder = st.empty()
    
#     for i in range(len(df)):
#         live_df = pd.concat([live_df, df.iloc[i:i+1]])
        
#         # ---------- الرسومات المتحركة ----------
#         fig, axs = plt.subplots(2, 2, figsize=(14,10))
#         axs = axs.flatten()
        
#         statuses = {}
        
#         for idx, factor in enumerate(['Temperature','Pressure','Flow','Energy']):
#             w = thresholds[factor]['Warning']
#             d = thresholds[factor]['Danger']
#             color = thresholds[factor]['color']
            
#             axs[idx].plot(live_df["Date"], live_df[factor], color=color, label=factor)
#             axs[idx].axhline(w, linestyle='--', color='orange', label='Warning')
#             axs[idx].axhline(d, linestyle='--', color='red', label='Danger')
#             axs[idx].set_title(factor)
#             axs[idx].legend()
            
#             # الحالة الحالية لكل عامل
#             val = live_df[factor].iloc[-1]
#             if val > d:
#                 statuses[factor] = "CRITICAL"
#             elif val > w:
#                 statuses[factor] = "WARNING"
#             else:
#                 statuses[factor] = "NORMAL"
        
#         graph_placeholder.pyplot(fig)
        
#         # عرض الحالات لكل عامل
#         status_text = " | ".join([f"{k}: {v}" for k,v in statuses.items()])
#         status_placeholder.markdown(f"### ⚠️ Current Status\n{status_text}")
        
#         # ---------- جدول تحليل موحد ----------
#         analysis_df = pd.DataFrame({
#             "Metric": ["Current", "Average", "Maximum", "Minimum"]
#         })
#         for factor in ['Temperature','Pressure','Flow','Energy']:
#             analysis_df[factor] = [
#                 round(live_df[factor].iloc[-1],2),
#                 round(live_df[factor].mean(),2),
#                 round(live_df[factor].max(),2),
#                 round(live_df[factor].min(),2)
#             ]
#         analysis_placeholder.markdown("### 📊 Unified Data Analysis Table")
#         analysis_placeholder.dataframe(analysis_df, use_container_width=True)
        
#         # ---------- جدول التنبؤ الموحد ----------
#         predictions = []
#         risks = []
#         for factor in ['Temperature','Pressure','Flow','Energy']:
#             pred = "Normal"
#             risk = "Low"
#             if len(live_df) >= 7:
#                 X = np.arange(len(live_df)).reshape(-1,1)
#                 y = live_df[factor].values
#                 model = LinearRegression()
#                 model.fit(X, y)
#                 slope = model.coef_[0]
#                 future_val = model.predict([[len(live_df)+5]])[0]
                
#                 w = thresholds[factor]['Warning']
#                 d = thresholds[factor]['Danger']
#                 if future_val > d or slope>0.15:
#                     pred = "Critical Expected"
#                     risk = "High"
#                 elif future_val > w or slope>0.08:
#                     pred = "Warning Expected"
#                     risk = "Medium"
#             predictions.append(pred)
#             risks.append(risk)
        
#         pred_df = pd.DataFrame({
#             "Factor": ['Temperature','Pressure','Flow','Energy'],
#             "Prediction": predictions,
#             "Risk Level": risks
#         })
#         prediction_placeholder.markdown("### 🔮 Unified Predictive Table")
#         prediction_placeholder.dataframe(pred_df, use_container_width=True)
        
#         time.sleep(0.1)
# ------------------------------------------------------------------
# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# from sklearn.linear_model import LinearRegression
# import time

# st.set_page_config(page_title="Live Pump Monitoring", layout="wide")
# st.title("🚰 Live Pump Condition Monitoring Dashboard")

# # -------------------------
# # إنشاء بيانات تجريبية
# # -------------------------
# dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
# data = []
# for d in dates:
#     day = d.day
#     temp = np.random.uniform(38, 48)
#     pressure = np.random.uniform(2.5, 3.5)
#     flow = np.random.uniform(45, 60)
#     energy = np.random.uniform(8, 11)
#     if 12 <= day <= 18:
#         temp += np.random.uniform(8, 15)
#         pressure += np.random.uniform(1.5, 2.5)
#         flow -= np.random.uniform(10, 20)
#         energy += np.random.uniform(3, 5)
#     data.append([d, temp, pressure, flow, energy])
# df = pd.DataFrame(data, columns=["Date", "Temperature", "Pressure", "Flow", "Energy"])

# # -------------------------
# # حدود الإنذار لكل عامل
# # -------------------------
# thresholds = {
#     'Temperature': {'Warning': 55, 'Danger': 70, 'color': 'red'},
#     'Pressure': {'Warning': 5, 'Danger': 7, 'color': 'blue'},
#     'Flow': {'Warning': 40, 'Danger': 30, 'color': 'green'},
#     'Energy': {'Warning': 12, 'Danger': 15, 'color': 'purple'}
# }

# # -------------------------
# # Recommendations per factor
# # -------------------------
# recommendations = {
#     "Temperature": {
#         "NORMAL": "Temperature within normal range. Continue monitoring.",
#         "WARNING": "Check cooling system, oil level, and reduce pump load if possible.",
#         "CRITICAL": "STOP the pump immediately and inspect motor and bearings."
#     },
#     "Pressure": {
#         "NORMAL": "Pressure is stable. No action required.",
#         "WARNING": "Inspect valves and check for partial blockage in pipelines.",
#         "CRITICAL": "Shut down the system and inspect pipelines and valves."
#     },
#     "Flow": {
#         "NORMAL": "Flow rate is normal. System operating efficiently.",
#         "WARNING": "Check filters, possible leaks, and pump speed.",
#         "CRITICAL": "STOP the pump and inspect for blockage or impeller damage."
#     },
#     "Energy": {
#         "NORMAL": "Energy consumption is normal.",
#         "WARNING": "Analyze motor load and efficiency. Check for mechanical friction.",
#         "CRITICAL": "STOP operation and inspect motor windings and electrical load."
#     }
# }

# # -------------------------
# # زر التشغيل
# # -------------------------
# start = st.button("▶️ Start Live Monitoring")

# if start:
#     live_df = pd.DataFrame(columns=df.columns)
    
#     # أماكن وضع الرسومات والجداول
#     graph_placeholder = st.empty()
#     analysis_placeholder = st.empty()
#     recommendation_placeholder = st.empty()
#     prediction_placeholder = st.empty()
    
#     for i in range(len(df)):
#         live_df = pd.concat([live_df, df.iloc[i:i+1]])
        
#         # ---------- الرسومات المتحركة ----------
#         fig, axs = plt.subplots(2, 2, figsize=(14,10))
#         axs = axs.flatten()
        
#         statuses = {}
        
#         for idx, factor in enumerate(['Temperature','Pressure','Flow','Energy']):
#             w = thresholds[factor]['Warning']
#             d = thresholds[factor]['Danger']
#             color = thresholds[factor]['color']
            
#             axs[idx].plot(live_df["Date"], live_df[factor], color=color, label=factor)
#             axs[idx].axhline(w, linestyle='--', color='orange', label='Warning')
#             axs[idx].axhline(d, linestyle='--', color='red', label='Danger')
#             axs[idx].set_title(factor)
#             axs[idx].legend()
            
#             # الحالة الحالية لكل عامل
#             val = live_df[factor].iloc[-1]
#             if factor != 'Flow':  # للـ Flow أقل = أسوأ
#                 if val > d:
#                     statuses[factor] = "CRITICAL"
#                 elif val > w:
#                     statuses[factor] = "WARNING"
#                 else:
#                     statuses[factor] = "NORMAL"
#             else:
#                 if val < d:
#                     statuses[factor] = "CRITICAL"
#                 elif val < w:
#                     statuses[factor] = "WARNING"
#                 else:
#                     statuses[factor] = "NORMAL"
        
#         graph_placeholder.pyplot(fig)
        
#         # ---------- جدول تحليل البيانات ----------
#         analysis_df = pd.DataFrame({
#             "Metric": ["Current", "Average", "Maximum", "Minimum"]
#         })
#         for factor in ['Temperature','Pressure','Flow','Energy']:
#             analysis_df[factor] = [
#                 round(live_df[factor].iloc[-1],2),
#                 round(live_df[factor].mean(),2),
#                 round(live_df[factor].max(),2),
#                 round(live_df[factor].min(),2)
#             ]
#         analysis_placeholder.markdown("### 📊 Data Analysis Table")
#         analysis_placeholder.dataframe(analysis_df, use_container_width=True)
        
#         # ---------- جدول التوصيات ----------
#         rec_factors = []
#         rec_statuses = []
#         rec_actions = []
#         for factor, status in statuses.items():
#             rec_factors.append(factor)
#             rec_statuses.append(status)
#             rec_actions.append(recommendations[factor][status])
#         rec_df = pd.DataFrame({
#             "Factor": rec_factors,
#             "Status": rec_statuses,
#             "Recommended Action": rec_actions
#         })
#         recommendation_placeholder.markdown("### 🛠️ Operational Recommendations")
#         recommendation_placeholder.dataframe(rec_df, use_container_width=True)
        
#         # ---------- جدول التنبؤات ----------
#         pred_factors = []
#         predictions = []
#         risks = []
#         for factor in ['Temperature','Pressure','Flow','Energy']:
#             pred = "Normal"
#             risk = "Low"
#             if len(live_df) >= 7:
#                 X = np.arange(len(live_df)).reshape(-1,1)
#                 y = live_df[factor].values
#                 model = LinearRegression()
#                 model.fit(X, y)
#                 slope = model.coef_[0]
#                 future_val = model.predict([[len(live_df)+5]])[0]
                
#                 w = thresholds[factor]['Warning']
#                 d = thresholds[factor]['Danger']
                
#                 if factor != 'Flow':
#                     if future_val > d or slope>0.15:
#                         pred = "Critical Expected"
#                         risk = "High"
#                     elif future_val > w or slope>0.08:
#                         pred = "Warning Expected"
#                         risk = "Medium"
#                 else:
#                     if future_val < d or slope<-0.15:
#                         pred = "Critical Expected"
#                         risk = "High"
#                     elif future_val < w or slope<-0.08:
#                         pred = "Warning Expected"
#                         risk = "Medium"
#             pred_factors.append(factor)
#             predictions.append(pred)
#             risks.append(risk)
#         pred_df = pd.DataFrame({
#             "Factor": pred_factors,
#             "Prediction": predictions,
#             "Risk Level": risks
#         })
#         prediction_placeholder.markdown("### 🔮 Prediction Table")
#         prediction_placeholder.dataframe(pred_df, use_container_width=True)
        
#         time.sleep(0.01)
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import time

st.set_page_config(page_title="Live Pump Monitoring", layout="wide")
st.title("🚰 Live Pump Condition Monitoring Dashboard")

# -------------------------
# إنشاء بيانات تجريبية
# -------------------------
dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")
data = []
for d in dates:
    day = d.day
    temp = np.random.uniform(38, 48)
    pressure = np.random.uniform(2.5, 3.5)
    flow = np.random.uniform(45, 60)
    energy = np.random.uniform(8, 11)
    if 12 <= day <= 18:
        temp += np.random.uniform(8, 15)
        pressure += np.random.uniform(1.5, 2.5)
        flow -= np.random.uniform(10, 20)
        energy += np.random.uniform(3, 5)
    data.append([d, temp, pressure, flow, energy])
df = pd.DataFrame(data, columns=["Date", "Temperature", "Pressure", "Flow", "Energy"])

# -------------------------
# حدود الإنذار لكل عامل
# -------------------------
thresholds = {
    'Temperature': {'Warning': 55, 'Danger': 70, 'color': 'red'},
    'Pressure': {'Warning': 5, 'Danger': 7, 'color': 'blue'},
    'Flow': {'Warning': 40, 'Danger': 30, 'color': 'green'},
    'Energy': {'Warning': 12, 'Danger': 15, 'color': 'purple'}
}

# -------------------------
# Recommendations per factor
# -------------------------
recommendations = {
    "Temperature": {
        "NORMAL": "Temperature within normal range. Continue monitoring.",
        "WARNING": "Check cooling system, oil level, and reduce pump load if possible.",
        "CRITICAL": "STOP the pump immediately and inspect motor and bearings."
    },
    "Pressure": {
        "NORMAL": "Pressure is stable. No action required.",
        "WARNING": "Inspect valves and check for partial blockage in pipelines.",
        "CRITICAL": "Shut down the system and inspect pipelines and valves."
    },
    "Flow": {
        "NORMAL": "Flow rate is normal. System operating efficiently.",
        "WARNING": "Check filters, possible leaks, and pump speed.",
        "CRITICAL": "STOP the pump and inspect for blockage or impeller damage."
    },
    "Energy": {
        "NORMAL": "Energy consumption is normal.",
        "WARNING": "Analyze motor load and efficiency. Check for mechanical friction.",
        "CRITICAL": "STOP operation and inspect motor windings and electrical load."
    }
}

# -------------------------
# زر التشغيل
# -------------------------
start = st.button("▶️ Start Live Monitoring")

if start:
    live_df = pd.DataFrame(columns=df.columns)
    
    # ---------- حاويات ثابتة لكل جدول ----------
    graph_placeholder = st.empty()
    analysis_container = st.container()
    recommendation_container = st.container()
    prediction_container = st.container()
    
    # نضع العناوين **ثابتة مرة واحدة** داخل كل container
    with analysis_container:
        st.markdown("### 📊 Data Analysis Table")
        analysis_placeholder = st.empty()

    with recommendation_container:
        st.markdown("### 🛠️ Operational Recommendations")
        recommendation_placeholder = st.empty()

    with prediction_container:
        st.markdown("### 🔮 Prediction Table")
        prediction_placeholder = st.empty()
    
    for i in range(len(df)):
        live_df = pd.concat([live_df, df.iloc[i:i+1]])
        
        # ---------- الرسومات المتحركة ----------
        fig, axs = plt.subplots(2, 2, figsize=(14,10))
        axs = axs.flatten()
        
        statuses = {}
        
        for idx, factor in enumerate(['Temperature','Pressure','Flow','Energy']):
            w = thresholds[factor]['Warning']
            d = thresholds[factor]['Danger']
            color = thresholds[factor]['color']
            
            axs[idx].plot(live_df["Date"], live_df[factor], color=color, label=factor)
            axs[idx].axhline(w, linestyle='--', color='orange', label='Warning')
            axs[idx].axhline(d, linestyle='--', color='red', label='Danger')
            axs[idx].set_title(factor)
            axs[idx].legend()
            
            # الحالة الحالية لكل عامل
            val = live_df[factor].iloc[-1]
            if factor != 'Flow':  # للـ Flow أقل = أسوأ
                if val > d:
                    statuses[factor] = "CRITICAL"
                elif val > w:
                    statuses[factor] = "WARNING"
                else:
                    statuses[factor] = "NORMAL"
            else:
                if val < d:
                    statuses[factor] = "CRITICAL"
                elif val < w:
                    statuses[factor] = "WARNING"
                else:
                    statuses[factor] = "NORMAL"
        
        graph_placeholder.pyplot(fig)
        
        # ---------- جدول تحليل البيانات ----------
        analysis_df = pd.DataFrame({
            "Metric": ["Current", "Average", "Maximum", "Minimum"]
        })
        for factor in ['Temperature','Pressure','Flow','Energy']:
            analysis_df[factor] = [
                round(live_df[factor].iloc[-1],2),
                round(live_df[factor].mean(),2),
                round(live_df[factor].max(),2),
                round(live_df[factor].min(),2)
            ]
        analysis_placeholder.dataframe(analysis_df, use_container_width=True)
        
        # ---------- جدول التوصيات ----------
        rec_factors = []
        rec_statuses = []
        rec_actions = []
        for factor, status in statuses.items():
            rec_factors.append(factor)
            rec_statuses.append(status)
            rec_actions.append(recommendations[factor][status])
        rec_df = pd.DataFrame({
            "Factor": rec_factors,
            "Status": rec_statuses,
            "Recommended Action": rec_actions
        })
        recommendation_placeholder.dataframe(rec_df, use_container_width=True)
        
        # ---------- جدول التنبؤات ----------
        pred_factors = []
        predictions = []
        risks = []
        for factor in ['Temperature','Pressure','Flow','Energy']:
            pred = "Normal"
            risk = "Low"
            if len(live_df) >= 7:
                X = np.arange(len(live_df)).reshape(-1,1)
                y = live_df[factor].values
                model = LinearRegression()
                model.fit(X, y)
                slope = model.coef_[0]
                future_val = model.predict([[len(live_df)+5]])[0]
                
                w = thresholds[factor]['Warning']
                d = thresholds[factor]['Danger']
                
                if factor != 'Flow':
                    if future_val > d or slope>0.15:
                        pred = "Critical Expected"
                        risk = "High"
                    elif future_val > w or slope>0.08:
                        pred = "Warning Expected"
                        risk = "Medium"
                else:
                    if future_val < d or slope<-0.15:
                        pred = "Critical Expected"
                        risk = "High"
                    elif future_val < w or slope<-0.08:
                        pred = "Warning Expected"
                        risk = "Medium"
            pred_factors.append(factor)
            predictions.append(pred)
            risks.append(risk)
        pred_df = pd.DataFrame({
            "Factor": pred_factors,
            "Prediction": predictions,
            "Risk Level": risks
        })
        prediction_placeholder.dataframe(pred_df, use_container_width=True)
        
        time.sleep(0.04)
