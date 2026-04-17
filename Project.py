import streamlit as st
import random
from openai import OpenAI

# --- إعداد نموذج نهى ---
# وضعت لك الإعدادات اللي كانت في صورتك بالضبط
client = OpenAI(
    api_key="sk-LkhLI47T_GkqVeeO4AXTFw", 
    base_url="https://elmodels.ngrok.app/v1"
)

# --- استدعاء نموذج نهى ---
def ask_nuha(prompt):
    try:
        response = client.chat.completions.create(
            model="nuha-2.0",
            messages=[{"role": "user", "content": prompt}],
            stream=False
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"خطأ في الاتصال بنموذج نهى: {e}"

# --- إعدادات واجهة المستخدم (تجربة المستخدم UX) ---
st.set_page_config(page_title="SafeHajj Dashboard", layout="wide")


st.markdown("""
    <style>
    .main { background-color: #0e1117; } 
    
    
    [data-testid="stMetricValue"] {
        color: #1f77b4 !important; 
        font-size: 30px;
    }
    [data-testid="stMetricLabel"] {
        color: #555555 !important; 
    }
    div[data-testid="stMetric"] {
        background-color: #ffffff;
        border: 2px solid #e6e9ef;
        padding: 15px;
        border-radius: 15px;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🕋 نظام SafeHajj - مراقبة الحجاج الذكية")
st.write("نموذج أولي للاكتشاف المبكر للإجهاد الحراري بدعم من ذكاء عِلم، تصميم فريق سند")

# ---  محاكاة بيانات الحجاج  ---
st.sidebar.header("🕹️ محاكاة الحساسات اللحظية")
heart_rate = st.sidebar.slider("نبض القلب (bpm)", 60, 150, 85)
temp = st.sidebar.slider("درجة حرارة الجسم (°C)", 36.5, 42.0, 37.0)
sweat_level = st.sidebar.slider("مستوى الجفاف (نسبة مئوية %)", 0, 100, 20)

# ---  عرض البيانات الحالية  ---
col1, col2, col3 = st.columns(3)
col1.metric("النبض", f"{heart_rate} bpm")
col2.metric("الحرارة", f"{temp} °C")
col3.metric("التعرق", f"{sweat_level}%")

st.divider()


# تحديد شروط الارتفاع لكل مستشعر
hr_high = heart_rate > 100
temp_high = temp > 38.5
sweat_high = sweat_level > 70

# حساب عدد المستشعرات المرتفعة
high_sensors_count = sum([hr_high, temp_high, sweat_high])

st.subheader("📊 حالة النظام والتحليل الذكي")

if high_sensors_count >= 2:
    # حالة الخطر الحقيقي: ارتفاع مستشعرين أو أكثر
    st.error("🚨 خطر حاد: تم رصد ارتفاع في أكثر من مؤشر! (تم إرسال بلاغ فوري للمسعفين)")
    
    # استشارة نموذج نهى 
    user_prompt = f"حاج لديه ارتفاع في {high_sensors_count} مستشعرات (نبض: {heart_rate}, حرارة: {temp}, تعرق: {sweat_level}%). قدم نصيحة إسعافية فورية."
    with st.spinner("جاري استشارة نموذج نهى 2.0..."):
        advice = ask_nuha(user_prompt)
        st.chat_message("assistant").write(f"**توصية نهى الطبية للمسعف:**\n\n{advice}")

elif high_sensors_count == 1:
    # حالة تنبيه: ارتفاع مستشعر واحد فقط
    st.error("🟠 تنبيه: أحد المستشعرات سجل قراءة مرتفعة. (يرجى المراقبة - لم يتم إرسال بلاغ للمسعفين بعد)")
    st.warning("الوضع الحالي تحت المراقبة التلقائية. سيتم تفعيل البلاغ في حال ارتفاع مستشعر آخر.")

else:
    # الحالة طبيعية
    st.success("✅ جميع المؤشرات ضمن النطاق الطبيعي.")
    st.info("نظام SafeHajj يعمل بكفاءة.")
