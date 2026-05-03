import streamlit as st
import random
import time

# --- إعدادات الصفحة ---
st.set_page_config(page_title="عالم الرفيق الذكي", page_icon="🐲", layout="wide")

# --- تصحيح الـ CSS (استخدام unsafe_allow_html=True) ---
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        height: 3em;
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
        border: none;
    }
    .pet-container {
        background: white;
        padding: 20px;
        border-radius: 25px;
        text-align: center;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.05);
        border: 1px solid #eee;
        margin-bottom: 20px;
    }
    .stat-card {
        background: white;
        padding: 10px 15px;
        border-radius: 10px;
        border-right: 5px solid #4CAF50;
        margin-bottom: 8px;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.02);
    }
    </style>
    """, unsafe_allow_html=True)

# --- تهيئة البيانات (Session State) ---
if 'points' not in st.session_state: st.session_state.points = 0
if 'xp' not in st.session_state: st.session_state.xp = 0
if 'level' not in st.session_state: st.session_state.level = 1
if 'keys' not in st.session_state: st.session_state.keys = 0
if 'tasks_list' not in st.session_state: st.session_state.tasks_list = []
if 'diary' not in st.session_state: st.session_state.diary = []

# --- مصفوفة الحكم (الجوائز المعرفية) ---
wisdom_pool = [
    "قانون السطوة: لا تظهر تفوقك على رئيسك دائماً.",
    "الذكاء الاجتماعي: الشخص الغاضب يسهل التلاعب به، حافظ على هدوئك.",
    "علم النفس: الصمت هو أفضل وسيلة لإرباك من يحاول استفزازك.",
    "الإنجاز الصغير اليوم هو حجر الزاوية لعظمة الغد."
]

# --- تقسيم الشاشة ---
col_sidebar, col_main = st.columns([1, 3])

with col_sidebar:
    st.markdown("### 📊 إحصائياتك")
    st.markdown(f"<div class='stat-card'>💰 العملات: <b>{st.session_state.points}</b></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='stat-card'>⭐ المستوى: <b>{st.session_state.level}</b></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='stat-card'>🔑 المفاتيح: <b>{st.session_state.keys}</b></div>", unsafe_allow_html=True)
    
    # شريط تقدم للمستوى القادم
    progress_val = (st.session_state.xp % 100) / 100
    st.write(f"التقدم للمستوى التالي: {int(progress_val*100)}%")
    st.progress(progress_val)

with col_main:
    # تحديد شكل الحيوان بناءً على المستوى
    pet_emoji = "🥚" if st.session_state.level == 1 else "🦖" if st.session_state.level == 2 else "🐉"
    
    st.markdown(f"""
        <div class="pet-container">
            <h1 style="font-size: 70px; margin: 0;">{pet_emoji}</h1>
            <p style="color: #666;">مرحباً بك! أنا أتطور معك كلما أنجزت مهامك.</p>
        </div>
    """, unsafe_allow_html=True)

    tabs = st.tabs(["📝 المهام", "🚪 الأبواب", "📖 المذكرات"])

    with tabs[0]:
        st.subheader("إضافة مهمة جديدة")
        t_input = st.text_input("ماذا ستفعل الآن؟", key="new_task_input")
        if st.button("إضافة المهمة"):
            if t_input:
                st.session_state.tasks_list.append(t_input)
                st.rerun()
        
        st.write("---")
        for i, task in enumerate(st.session_state.tasks_list):
            c1, c2 = st.columns([4, 1])
            with c1: st.info(task)
            with c2:
                if st.button("تم ✅", key=f"btn_{i}"):
                    st.session_state.points += 30
                    st.session_state.xp += 25
                    # تحديث المستوى تلقائياً
                    st.session_state.level = (st.session_state.xp // 100) + 1
                    # فرصة للحصول على مفتاح
                    if random.random() > 0.7: st.session_state.keys += 1
                    st.session_state.tasks_list.pop(i)
                    st.toast("عمل رائع! +30 نقطة")
                    st.rerun()

    with tabs[1]:
        st.subheader("الأبواب الغامضة (تحتاج مفاتيح)")
        if st.session_state.keys > 0:
            if st.button("🔓 استخدم مفتاحاً لفتح الباب"):
                st.session_state.keys -= 1
                st.success(random.choice(wisdom_pool))
        else:
            st.warning("لا تملك مفاتيح كافية حالياً. أنجز المهام للحصول عليها!")

    with tabs[2]:
        st.subheader("دفتر مذكراتك")
        note = st.text_area("اكتب ما يجول في خاطرك...")
        if st.button("حفظ المذكرات"):
            if note:
                st.session_state.diary.append({"date": time.strftime("%Y-%m-%d"), "text": note})
                st.success("تم الحفظ بنجاح!")
        
        for d in reversed(st.session_state.diary):
            with st.expander(f"تاريخ: {d['date']}"):
                st.write(d['text'])
