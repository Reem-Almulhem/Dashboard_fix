# # # import streamlit as st
# # # import pandas as pd
# # # import numpy as np
# # # import matplotlib.pyplot as plt
# # # import time
# # # from sklearn.linear_model import LinearRegression

# # # st.set_page_config(page_title="Tank Water Monitoring", layout="wide")
# # # st.title("💧 Tank Water Quality Monitoring Dashboard")

# # # # -------------------------
# # # # إنشاء بيانات تجريبية
# # # # -------------------------
# # # dates = pd.date_range("2024-01-01", periods=120, freq="H")

# # # data = []
# # # for i, d in enumerate(dates):
# # #     ph = np.random.uniform(6.8, 8.2)
# # #     conductivity = np.random.uniform(400, 750)
# # #     volume = np.random.uniform(50, 85)

# # #     # إدخال مشاكل
# # #     if 40 <= i <= 55:
# # #         ph += np.random.uniform(1.2, 2.0)
# # #         conductivity += np.random.uniform(400, 700)
# # #         volume -= np.random.uniform(25, 35)

# # #     data.append([d, ph, conductivity, volume])

# # # df = pd.DataFrame(data, columns=["Time", "pH", "Conductivity", "Volume"])

# # # # -------------------------
# # # # حدود كل عامل
# # # # -------------------------
# # # limits = {
# # #     "pH": {"warning": 8.5, "danger": 9.5, "color": "red"},
# # #     "Conductivity": {"warning": 800, "danger": 1200, "color": "blue"},
# # #     "Volume": {"warning": 40, "danger": 20, "color": "green"},
# # # }

# # # # -------------------------
# # # # زر التشغيل
# # # # -------------------------
# # # start = st.button("▶️ Start Tank Monitoring")

# # # if start:
# # #     live_df = pd.DataFrame(columns=df.columns)

# # #     chart_box = st.empty()
# # #     status_box = st.empty()
# # #     analysis_box = st.empty()
# # #     prediction_box = st.empty()

# # #     for i in range(len(df)):
# # #         live_df = pd.concat([live_df, df.iloc[i:i+1]])

# # #         # ---------- رسم حي واحد ----------
# # #         fig, ax = plt.subplots(figsize=(14, 6))

# # #         statuses = {}

# # #         for factor, cfg in limits.items():
# # #             ax.plot(live_df["Time"], live_df[factor], label=factor, color=cfg["color"])
# # #             ax.axhline(cfg["warning"], linestyle="--", color="orange")
# # #             ax.axhline(cfg["danger"], linestyle="--", color="red")

# # #             val = live_df[factor].iloc[-1]
# # #             if factor == "Volume":
# # #                 if val < cfg["danger"]:
# # #                     statuses[factor] = "CRITICAL"
# # #                 elif val < cfg["warning"]:
# # #                     statuses[factor] = "WARNING"
# # #                 else:
# # #                     statuses[factor] = "NORMAL"
# # #             else:
# # #                 if val > cfg["danger"]:
# # #                     statuses[factor] = "CRITICAL"
# # #                 elif val > cfg["warning"]:
# # #                     statuses[factor] = "WARNING"
# # #                 else:
# # #                     statuses[factor] = "NORMAL"

# # #         ax.set_title("Live Tank Water Parameters")
# # #         ax.legend()
# # #         chart_box.pyplot(fig)
# # #         plt.close(fig)

# # #         # ---------- الحالة ----------
# # #         status_box.markdown(
# # #             "### 🚦 Current Status\n" +
# # #             " | ".join([f"**{k}**: {v}" for k, v in statuses.items()])
# # #         )

# # #         # ---------- جدول التحليل ----------
# # #         analysis_df = pd.DataFrame({"Metric": ["Current", "Average", "Max", "Min"]})
# # #         for factor in limits.keys():
# # #             analysis_df[factor] = [
# # #                 round(live_df[factor].iloc[-1], 2),
# # #                 round(live_df[factor].mean(), 2),
# # #                 round(live_df[factor].max(), 2),
# # #                 round(live_df[factor].min(), 2),
# # #             ]

# # #         analysis_box.markdown("### 📊 Water Quality Analysis")
# # #         analysis_box.dataframe(analysis_df, use_container_width=True)

# # #         # ---------- جدول التنبؤ ----------
# # #         preds = []
# # #         risks = []

# # #         for factor in limits.keys():
# # #             pred = "Normal"
# # #             risk = "Low"

# # #             if len(live_df) >= 10:
# # #                 X = np.arange(len(live_df)).reshape(-1, 1)
# # #                 y = live_df[factor].values
# # #                 model = LinearRegression()
# # #                 model.fit(X, y)
# # #                 future = model.predict([[len(live_df) + 5]])[0]

# # #                 if factor == "Volume":
# # #                     if future < limits[factor]["danger"]:
# # #                         pred, risk = "Critical Expected", "High"
# # #                     elif future < limits[factor]["warning"]:
# # #                         pred, risk = "Warning Expected", "Medium"
# # #                 else:
# # #                     if future > limits[factor]["danger"]:
# # #                         pred, risk = "Critical Expected", "High"
# # #                     elif future > limits[factor]["warning"]:
# # #                         pred, risk = "Warning Expected", "Medium"

# # #             preds.append(pred)
# # #             risks.append(risk)

# # #         pred_df = pd.DataFrame({
# # #             "Parameter": list(limits.keys()),
# # #             "Prediction": preds,
# # #             "Risk Level": risks
# # #         })

# # #         prediction_box.markdown("### 🔮 Predictive Risk Assessment")
# # #         prediction_box.dataframe(pred_df, use_container_width=True)

# # #         time.sleep(0.3)
# # import streamlit as st
# # import pandas as pd
# # import numpy as np
# # import matplotlib.pyplot as plt
# # import time
# # from sklearn.linear_model import LinearRegression

# # st.set_page_config(page_title="Tank Water Monitoring", layout="wide")
# # st.title("💧 Tank Water Quality Monitoring Dashboard")

# # # -------------------------
# # # إنشاء بيانات تجريبية
# # # -------------------------
# # dates = pd.date_range("2024-01-01", periods=120, freq="H")

# # data = []
# # for i, d in enumerate(dates):
# #     ph = np.random.uniform(6.8, 8.2)
# #     conductivity = np.random.uniform(400, 750)
# #     volume = np.random.uniform(50, 85)

# #     # إدخال مشاكل
# #     if 40 <= i <= 55:
# #         ph += np.random.uniform(1.2, 2.0)
# #         conductivity += np.random.uniform(400, 700)
# #         volume -= np.random.uniform(25, 35)

# #     data.append([d, ph, conductivity, volume])

# # df = pd.DataFrame(data, columns=["Time", "pH", "Conductivity", "Volume"])

# # # -------------------------
# # # حدود كل عامل
# # # -------------------------
# # limits = {
# #     "pH": {"warning": 8.5, "danger": 9.5, "color": "red"},
# #     "Conductivity": {"warning": 800, "danger": 1200, "color": "blue"},
# #     "Volume": {"warning": 40, "danger": 20, "color": "green"},
# # }

# # # -------------------------
# # # توصيات التشغيل لكل عامل
# # # -------------------------
# # recommendations = {
# #     "pH": {
# #         "NORMAL": "pH is within normal range.",
# #         "WARNING": "Check chemical dosing and water source.",
# #         "CRITICAL": "STOP water use and correct pH immediately."
# #     },
# #     "Conductivity": {
# #         "NORMAL": "Conductivity is stable.",
# #         "WARNING": "Inspect water treatment system and check for contaminants.",
# #         "CRITICAL": "Stop operations and investigate water source."
# #     },
# #     "Volume": {
# #         "NORMAL": "Tank volume is sufficient.",
# #         "WARNING": "Refill tank or reduce consumption.",
# #         "CRITICAL": "Stop usage and refill immediately."
# #     }
# # }

# # # -------------------------
# # # زر التشغيل
# # # -------------------------
# # start = st.button("▶️ Start Tank Monitoring")

# # if start:
# #     live_df = pd.DataFrame(columns=df.columns)

# #     chart_box = st.empty()
# #     analysis_box = st.empty()
# #     recommendation_box = st.empty()
# #     prediction_box = st.empty()

# #     n_points = 50  # آخر 50 نقطة للعرض لتسريع الرسم

# #     for i in range(len(df)):
# #         live_df = pd.concat([live_df, df.iloc[i:i+1]])
# #         recent_df = live_df.tail(n_points)

# #         # ---------- رسم حي ----------
# #         fig, ax = plt.subplots(figsize=(14,6))
# #         statuses = {}

# #         for factor, cfg in limits.items():
# #             ax.plot(recent_df["Time"], recent_df[factor], label=factor, color=cfg["color"])
# #             ax.axhline(cfg["warning"], linestyle="--", color="orange")
# #             ax.axhline(cfg["danger"], linestyle="--", color="red")

# #             val = live_df[factor].iloc[-1]
# #             if factor == "Volume":
# #                 if val < cfg["danger"]:
# #                     statuses[factor] = "CRITICAL"
# #                 elif val < cfg["warning"]:
# #                     statuses[factor] = "WARNING"
# #                 else:
# #                     statuses[factor] = "NORMAL"
# #             else:
# #                 if val > cfg["danger"]:
# #                     statuses[factor] = "CRITICAL"
# #                 elif val > cfg["warning"]:
# #                     statuses[factor] = "WARNING"
# #                 else:
# #                     statuses[factor] = "NORMAL"

# #         ax.set_title("Live Tank Water Parameters")
# #         ax.legend()
# #         chart_box.pyplot(fig)
# #         plt.close(fig)

# #         # ---------- جدول تحليل البيانات ----------
# #         analysis_df = pd.DataFrame({"Metric": ["Current", "Average", "Max", "Min"]})
# #         for factor in limits.keys():
# #             analysis_df[factor] = [
# #                 round(live_df[factor].iloc[-1],2),
# #                 round(live_df[factor].mean(),2),
# #                 round(live_df[factor].max(),2),
# #                 round(live_df[factor].min(),2)
# #             ]
# #         analysis_box.markdown("### 📊 Water Quality Analysis Table")
# #         analysis_box.dataframe(analysis_df, use_container_width=True)

# #         # ---------- جدول التوصيات ----------
# #         rec_factors = []
# #         rec_statuses = []
# #         rec_actions = []
# #         for factor, status in statuses.items():
# #             rec_factors.append(factor)
# #             rec_statuses.append(status)
# #             rec_actions.append(recommendations[factor][status])
# #         rec_df = pd.DataFrame({
# #             "Parameter": rec_factors,
# #             "Status": rec_statuses,
# #             "Recommended Action": rec_actions
# #         })
# #         recommendation_box.markdown("### 🛠️ Operational Recommendations")
# #         recommendation_box.dataframe(rec_df, use_container_width=True)

# #         # ---------- جدول التنبؤ ----------
# #         pred_factors = []
# #         predictions = []
# #         risks = []

# #         for factor in limits.keys():
# #             pred = "Normal"
# #             risk = "Low"
# #             if len(live_df) >= 10:
# #                 X = np.arange(len(live_df)).reshape(-1,1)
# #                 y = live_df[factor].values
# #                 model = LinearRegression()
# #                 model.fit(X,y)
# #                 future = model.predict([[len(live_df)+5]])[0]

# #                 if factor == "Volume":
# #                     if future < limits[factor]["danger"]:
# #                         pred, risk = "Critical Expected", "High"
# #                     elif future < limits[factor]["warning"]:
# #                         pred, risk = "Warning Expected", "Medium"
# #                 else:
# #                     if future > limits[factor]["danger"]:
# #                         pred, risk = "Critical Expected", "High"
# #                     elif future > limits[factor]["warning"]:
# #                         pred, risk = "Warning Expected", "Medium"

# #             pred_factors.append(factor)
# #             predictions.append(pred)
# #             risks.append(risk)

# #         pred_df = pd.DataFrame({
# #             "Parameter": pred_factors,
# #             "Prediction": predictions,
# #             "Risk Level": risks
# #         })
# #         prediction_box.markdown("### 🔮 Predictive Risk Assessment")
# #         prediction_box.dataframe(pred_df, use_container_width=True)

# #         time.sleep(0.05)  # سرعة التحديث
# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import time
# from sklearn.linear_model import LinearRegression

# st.set_page_config(page_title="Tank Water Monitoring", layout="wide")
# st.title("💧 Tank Water Quality Monitoring Dashboard")

# # -------------------------
# # إنشاء بيانات تجريبية لسنة كاملة
# # -------------------------
# dates = pd.date_range("2024-01-01", "2024-12-31", freq="H")

# data = []
# for i, d in enumerate(dates):
#     ph = np.random.uniform(6.8, 8.2)
#     conductivity = np.random.uniform(400, 750)
#     volume = np.random.uniform(50, 85)

#     # إدخال مشاكل عشوائية
#     if 4000 <= i <= 4050:
#         ph += np.random.uniform(1.2, 2.0)
#         conductivity += np.random.uniform(400, 700)
#         volume -= np.random.uniform(25, 35)

#     data.append([d, ph, conductivity, volume])

# df = pd.DataFrame(data, columns=["Time", "pH", "Conductivity", "Volume"])

# # -------------------------
# # حدود كل عامل
# # -------------------------
# limits = {
#     "pH": {"warning": 8.5, "danger": 9.5, "color": "red"},
#     "Conductivity": {"warning": 800, "danger": 1200, "color": "blue"},
#     "Volume": {"warning": 40, "danger": 20, "color": "green"},
# }

# # -------------------------
# # توصيات التشغيل لكل عامل
# # -------------------------
# recommendations = {
#     "pH": {
#         "NORMAL": "pH is within normal range.",
#         "WARNING": "Check chemical dosing and water source.",
#         "CRITICAL": "STOP water use and correct pH immediately."
#     },
#     "Conductivity": {
#         "NORMAL": "Conductivity is stable.",
#         "WARNING": "Inspect water treatment system and check for contaminants.",
#         "CRITICAL": "Stop operations and investigate water source."
#     },
#     "Volume": {
#         "NORMAL": "Tank volume is sufficient.",
#         "WARNING": "Refill tank or reduce consumption.",
#         "CRITICAL": "Stop usage and refill immediately."
#     }
# }

# # -------------------------
# # زر التشغيل
# # -------------------------
# start = st.button("▶️ Start Tank Monitoring")

# if start:
#     live_df = pd.DataFrame(columns=df.columns)

#     chart_box = st.empty()

#     # ---------- إنشاء containers ثابتة لكل جدول مع العنوان ----------
#     analysis_container = st.container()
#     recommendation_container = st.container()
#     prediction_container = st.container()

#     with analysis_container:
#         st.markdown("### 📊 Water Quality Analysis Table")
#         analysis_placeholder = st.empty()

#     with recommendation_container:
#         st.markdown("### 🛠️ Operational Recommendations")
#         recommendation_placeholder = st.empty()

#     with prediction_container:
#         st.markdown("### 🔮 Predictive Risk Assessment")
#         prediction_placeholder = st.empty()

#     n_points = 50  # عرض آخر 50 نقطة لتسريع الرسم

#     for i in range(len(df)):
#         live_df = pd.concat([live_df, df.iloc[i:i+1]])
#         recent_df = live_df.tail(n_points)

#         # ---------- رسم حي ----------
#         fig, ax = plt.subplots(figsize=(14,6))
#         statuses = {}

#         for factor, cfg in limits.items():
#             ax.plot(recent_df["Time"], recent_df[factor], label=factor, color=cfg["color"])
#             ax.axhline(cfg["warning"], linestyle="--", color="orange")
#             ax.axhline(cfg["danger"], linestyle="--", color="red")

#             val = live_df[factor].iloc[-1]
#             if factor == "Volume":
#                 if val < cfg["danger"]:
#                     statuses[factor] = "CRITICAL"
#                 elif val < cfg["warning"]:
#                     statuses[factor] = "WARNING"
#                 else:
#                     statuses[factor] = "NORMAL"
#             else:
#                 if val > cfg["danger"]:
#                     statuses[factor] = "CRITICAL"
#                 elif val > cfg["warning"]:
#                     statuses[factor] = "WARNING"
#                 else:
#                     statuses[factor] = "NORMAL"

#         ax.set_title("Live Tank Water Parameters")
#         ax.legend()
#         chart_box.pyplot(fig)
#         plt.close(fig)

#         # ---------- جدول تحليل البيانات ----------
#         analysis_df = pd.DataFrame({"Metric": ["Current", "Average", "Max", "Min"]})
#         for factor in limits.keys():
#             analysis_df[factor] = [
#                 round(live_df[factor].iloc[-1],2),
#                 round(live_df[factor].mean(),2),
#                 round(live_df[factor].max(),2),
#                 round(live_df[factor].min(),2)
#             ]
#         analysis_placeholder.dataframe(analysis_df, use_container_width=True)

#         # ---------- جدول التوصيات ----------
#         rec_factors, rec_statuses, rec_actions = [], [], []
#         for factor, status in statuses.items():
#             rec_factors.append(factor)
#             rec_statuses.append(status)
#             rec_actions.append(recommendations[factor][status])
#         rec_df = pd.DataFrame({
#             "Parameter": rec_factors,
#             "Status": rec_statuses,
#             "Recommended Action": rec_actions
#         })
#         recommendation_placeholder.dataframe(rec_df, use_container_width=True)

#         # ---------- جدول التنبؤ ----------
#         pred_factors, predictions, risks = [], [], []
#         for factor in limits.keys():
#             pred, risk = "Normal", "Low"
#             if len(live_df) >= 10:
#                 X = np.arange(len(live_df)).reshape(-1,1)
#                 y = live_df[factor].values
#                 model = LinearRegression()
#                 model.fit(X,y)
#                 future = model.predict([[len(live_df)+5]])[0]

#                 if factor == "Volume":
#                     if future < limits[factor]["danger"]:
#                         pred, risk = "Critical Expected", "High"
#                     elif future < limits[factor]["warning"]:
#                         pred, risk = "Warning Expected", "Medium"
#                 else:
#                     if future > limits[factor]["danger"]:
#                         pred, risk = "Critical Expected", "High"
#                     elif future > limits[factor]["warning"]:
#                         pred, risk = "Warning Expected", "Medium"

#             pred_factors.append(factor)
#             predictions.append(pred)
#             risks.append(risk)

#         pred_df = pd.DataFrame({
#             "Parameter": pred_factors,
#             "Prediction": predictions,
#             "Risk Level": risks
#         })
#         prediction_placeholder.dataframe(pred_df, use_container_width=True)

#         time.sleep(0.04)  # سرعة التحديث
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import time
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="Tank Water Monitoring", layout="wide")
st.title("💧 Tank Water Quality Monitoring Dashboard")

# -------------------------
# إنشاء بيانات تجريبية 120 ساعة
# -------------------------
dates = pd.date_range("2024-01-01", periods=120, freq="H")

data = []
for i, d in enumerate(dates):
    ph = np.random.uniform(6.8, 8.2)
    conductivity = np.random.uniform(400, 750)
    volume = np.random.uniform(50, 85)

    # إدخال مشاكل عشوائية
    if 40 <= i <= 55:
        ph += np.random.uniform(1.2, 2.0)
        conductivity += np.random.uniform(400, 700)
        volume -= np.random.uniform(25, 35)

    data.append([d, ph, conductivity, volume])

df = pd.DataFrame(data, columns=["Time", "pH", "Conductivity", "Volume"])

# -------------------------
# حدود كل عامل
# -------------------------
limits = {
    "pH": {"warning": 8.5, "danger": 9.5, "color": "red"},
    "Conductivity": {"warning": 800, "danger": 1200, "color": "blue"},
    "Volume": {"warning": 40, "danger": 20, "color": "green"},
}

# -------------------------
# توصيات التشغيل لكل عامل
# -------------------------
recommendations = {
    "pH": {
        "NORMAL": "pH is within normal range.",
        "WARNING": "Check chemical dosing and water source.",
        "CRITICAL": "STOP water use and correct pH immediately."
    },
    "Conductivity": {
        "NORMAL": "Conductivity is stable.",
        "WARNING": "Inspect water treatment system and check for contaminants.",
        "CRITICAL": "Stop operations and investigate water source."
    },
    "Volume": {
        "NORMAL": "Tank volume is sufficient.",
        "WARNING": "Refill tank or reduce consumption.",
        "CRITICAL": "Stop usage and refill immediately."
    }
}

# -------------------------
# زر التشغيل
# -------------------------
start = st.button("▶️ Start Tank Monitoring")

if start:
    live_df = pd.DataFrame(columns=df.columns)

    chart_box = st.empty()

    # ---------- إنشاء containers ثابتة لكل جدول مع العنوان ----------
    analysis_container = st.container()
    recommendation_container = st.container()
    prediction_container = st.container()

    with analysis_container:
        st.markdown("### 📊 Water Quality Analysis Table")
        analysis_placeholder = st.empty()

    with recommendation_container:
        st.markdown("### 🛠️ Operational Recommendations")
        recommendation_placeholder = st.empty()

    with prediction_container:
        st.markdown("### 🔮 Predictive Risk Assessment")
        prediction_placeholder = st.empty()

    n_points = 50  # عرض آخر 50 نقطة لتسريع الرسم

    for i in range(len(df)):
        live_df = pd.concat([live_df, df.iloc[i:i+1]])
        recent_df = live_df.tail(n_points)

        # ---------- رسم حي ----------
        fig, ax = plt.subplots(figsize=(14,6))
        statuses = {}

        for factor, cfg in limits.items():
            ax.plot(recent_df["Time"], recent_df[factor], label=factor, color=cfg["color"])
            ax.axhline(cfg["warning"], linestyle="--", color="orange")
            ax.axhline(cfg["danger"], linestyle="--", color="red")

            val = live_df[factor].iloc[-1]
            if factor == "Volume":
                if val < cfg["danger"]:
                    statuses[factor] = "CRITICAL"
                elif val < cfg["warning"]:
                    statuses[factor] = "WARNING"
                else:
                    statuses[factor] = "NORMAL"
            else:
                if val > cfg["danger"]:
                    statuses[factor] = "CRITICAL"
                elif val > cfg["warning"]:
                    statuses[factor] = "WARNING"
                else:
                    statuses[factor] = "NORMAL"

        ax.set_title("Live Tank Water Parameters")
        ax.legend()
        chart_box.pyplot(fig)
        plt.close(fig)

        # ---------- جدول تحليل البيانات ----------
        analysis_df = pd.DataFrame({"Metric": ["Current", "Average", "Max", "Min"]})
        for factor in limits.keys():
            analysis_df[factor] = [
                round(live_df[factor].iloc[-1],2),
                round(live_df[factor].mean(),2),
                round(live_df[factor].max(),2),
                round(live_df[factor].min(),2)
            ]
        analysis_placeholder.dataframe(analysis_df, use_container_width=True)

        # ---------- جدول التوصيات ----------
        rec_factors, rec_statuses, rec_actions = [], [], []
        for factor, status in statuses.items():
            rec_factors.append(factor)
            rec_statuses.append(status)
            rec_actions.append(recommendations[factor][status])
        rec_df = pd.DataFrame({
            "Parameter": rec_factors,
            "Status": rec_statuses,
            "Recommended Action": rec_actions
        })
        recommendation_placeholder.dataframe(rec_df, use_container_width=True)

        # ---------- جدول التنبؤ ----------
        pred_factors, predictions, risks = [], [], []
        for factor in limits.keys():
            pred, risk = "Normal", "Low"
            if len(live_df) >= 10:
                X = np.arange(len(live_df)).reshape(-1,1)
                y = live_df[factor].values
                model = LinearRegression()
                model.fit(X,y)
                future = model.predict([[len(live_df)+5]])[0]

                if factor == "Volume":
                    if future < limits[factor]["danger"]:
                        pred, risk = "Critical Expected", "High"
                    elif future < limits[factor]["warning"]:
                        pred, risk = "Warning Expected", "Medium"
                else:
                    if future > limits[factor]["danger"]:
                        pred, risk = "Critical Expected", "High"
                    elif future > limits[factor]["warning"]:
                        pred, risk = "Warning Expected", "Medium"

            pred_factors.append(factor)
            predictions.append(pred)
            risks.append(risk)

        pred_df = pd.DataFrame({
            "Parameter": pred_factors,
            "Prediction": predictions,
            "Risk Level": risks
        })
        prediction_placeholder.dataframe(pred_df, use_container_width=True)

        time.sleep(0.04)  # سرعة التحديث
