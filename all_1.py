import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import time
from sklearn.linear_model import LinearRegression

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
# إعدادات لكل عامل
# -------------------------
factors = {
    'Temperature': {'Warning': 55, 'Danger': 70, 'color': 'red'},
    'Pressure': {'Warning': 5, 'Danger': 7, 'color': 'blue'},
    'Flow': {'Warning': 40, 'Danger': 30, 'color': 'green'},
    'Energy': {'Warning': 12, 'Danger': 15, 'color': 'purple'}
}

# -------------------------
# زر التشغيل
# -------------------------
start = st.button("▶️ Start Live Monitoring")

if start:
    live_df = pd.DataFrame(columns=df.columns)
    
    # عناصر الصفحة
    graph_placeholder = st.empty()
    status_placeholder = st.empty()
    analysis_placeholder = st.empty()
    prediction_placeholder = st.empty()
    
    for i in range(len(df)):
        live_df = pd.concat([live_df, df.iloc[i:i+1]])
        
        # ---------- الرسم الواحد بأربع منحنيات ----------
        fig, ax = plt.subplots(figsize=(14,7))
        statuses = {}
        
        for factor, settings in factors.items():
            color = settings['color']
            w = settings['Warning']
            d = settings['Danger']
            
            ax.plot(live_df["Date"], live_df[factor], color=color, label=factor)
            ax.axhline(w, linestyle='--', color='orange', label=f'{factor} Warning' if i==0 else "")
            ax.axhline(d, linestyle='--', color='red', label=f'{factor} Danger' if i==0 else "")
            
            # الحالة الحالية
            val = live_df[factor].iloc[-1]
            if val > d:
                statuses[factor] = "CRITICAL"
            elif val > w:
                statuses[factor] = "WARNING"
            else:
                statuses[factor] = "NORMAL"
        
        ax.set_title("Live Pump Monitoring - All Factors")
        ax.legend()
        graph_placeholder.pyplot(fig)
        
        # ---------- عرض الحالة الحالية ----------
        status_text = " | ".join([f"{k}: {v}" for k,v in statuses.items()])
        status_placeholder.markdown(f"### ⚠️ Current Status\n{status_text}")
        
        # ---------- جدول تحليل موحد ----------
        analysis_df = pd.DataFrame({"Metric": ["Current", "Average", "Maximum", "Minimum"]})
        for factor in factors.keys():
            analysis_df[factor] = [
                round(live_df[factor].iloc[-1],2),
                round(live_df[factor].mean(),2),
                round(live_df[factor].max(),2),
                round(live_df[factor].min(),2)
            ]
        analysis_placeholder.markdown("### 📊 Unified Data Analysis Table")
        analysis_placeholder.dataframe(analysis_df, use_container_width=True)
        
        # ---------- جدول التنبؤ الموحد ----------
        predictions = []
        risks = []
        for factor in factors.keys():
            pred = "Normal"
            risk = "Low"
            if len(live_df) >= 7:
                X = np.arange(len(live_df)).reshape(-1,1)
                y = live_df[factor].values
                model = LinearRegression()
                model.fit(X, y)
                slope = model.coef_[0]
                future_val = model.predict([[len(live_df)+5]])[0]
                
                w = factors[factor]['Warning']
                d = factors[factor]['Danger']
                if future_val > d or slope>0.15:
                    pred = "Critical Expected"
                    risk = "High"
                elif future_val > w or slope>0.08:
                    pred = "Warning Expected"
                    risk = "Medium"
            predictions.append(pred)
            risks.append(risk)
        
        pred_df = pd.DataFrame({
            "Factor": list(factors.keys()),
            "Prediction": predictions,
            "Risk Level": risks
        })
        prediction_placeholder.markdown("### 🔮 Unified Predictive Table")
        prediction_placeholder.dataframe(pred_df, use_container_width=True)
        
        time.sleep(0.1)
