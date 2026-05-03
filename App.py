import streamlit as st
import random
import time

# --- إعدادات الصفحة والتصميم البصري (CSS) ---
st.set_page_config(page_title="عالم الرفيق الذكي", page_icon="🐲", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        height: 3em;
        background-color: #4CAF50;
        color: white;
        transition: 0.3s;
    }
    .stButton>button:hover { background-color: #45a049; transform: scale(1.05); }
    .pet-container {
        background: white;
        padding: 30px;
        border-radius: 30px;
        text-align: center;
        box-shadow: 0px 10px 20px rgba(0,0,0,0.1);
        border: 2px solid #e0e0e0;
    }
    .stat-card {
        background: #ffffff;
        padding: 15px;
        border-radius: 15px;
        border-left: 5px solid #4CAF50;
        margin-bottom: 10px;
    }
    .wisdom-box {
        background: #2c3e50;
        color: #ecf0f1;
        padding: 20px;
        border-radius: 15px;
        font-style: italic;
    }
    </style>
    """, unsafe_allow_status=True)

# --- تهيئة البيانات ---
if 'points' not in st.session_state: st.session_state.points = 0
if 'level' not in st.session_state: st.session_state.level = 1
if 'xp' not in st.session_state: st.session_state.xp = 0
if 'keys' not in st.session_state: st.session_state.keys = 0
if 'pet_mood' not in st.session_state: st.session_state.pet_mood = "سعيد"
if 'inventory' not in st.session_state: st.session_state.inventory = []
if 'diary' not in st.session_state: st.session_state.diary = []

# --- منطق المستويات ---
def check_level():
    new_level = (st.session_state.xp // 100) + 1
    if new_level > st.session_state.level:
        st.session_state.level = new_level
        st.balloons()
        st.toast(f"🎉 رائع! تطور صديقك للمستوى {new_level}")

# --- محتوى الأبواب ---
wisdom_pool = [
    "قانون السطوة: لا تظهر تفوقك على رئيسك دائماً.",
    "الذكاء الاجتماعي: الشخص الذي يغضب بسرعة هو شخص يسهل التلاعب به.",
    "في علم النفس: الصمت أحياناً هو أقوى رد فعل لإرباك الخصم.",
    "الإنجاز الصغير اليوم هو أساس العظمة غداً."
]

# --- تقسيم الواجهة ---
col_sidebar, col_main = st.columns([1, 3])

with col_sidebar:
    st.markdown("### 📊 لوحة التحكم")
    st.markdown(f"<div class='stat-card'>💰 النقاط: <b>{st.session_state.points}</b></div>", unsafe_allow_status=True)
    st.markdown(f"<div class='stat-card'>⭐ المستوى: <b>{st.session_state.level}</b></div>", unsafe_allow_status=True)
    st.markdown(f"<div class='stat-card'>🔑 المفاتيح: <b>{st.session_state.keys}</b></div>", unsafe_allow_status=True)
    
    st.divider()
    st.markdown("### 🎒 المخزون")
    if not st.session_state.inventory: st.write("حقيبتك فارغة..")
    for item in st.session_state.inventory:
        st.caption(f"• {item}")

with col_main:
    # عرض الحيوان بتصميم جذاب
    pet_emoji = "🥚" if st.session_state.level == 1 else "🦖" if st.session_state.level == 2 else "🐉"
    
    st.markdown(f"""
        <div class="pet-container">
            <h1 style="font-size: 80px; margin: 0;">{pet_emoji}</h1>
            <h3>الحالة: {st.session_state.pet_mood}</h3>
            <p>'تحدث معي بعد إنهاء مهامك!'</p>
        </div>
    """, unsafe_allow_status=True)

    # قسم التفاعل والمهام
    tabs = st.tabs(["✅ المهام اليومية", "🛍️ المتجر الملكي", "🚪 أبواب الحكمة", "📖 المذكرات"])

    with tabs[0]:
        st.subheader("ماذا سننجز اليوم؟")
        task_input = st.text_input("", placeholder="اكتب مهمة تتطلب جهداً...")
        if st.button("إضافة مهمة للقائمة"):
            if task_input:
                st.session_state.setdefault('tasks_list', []).append(task_input)
                st.rerun()
        
        for task in st.session_state.get('tasks_list', []):
            c1, c2 = st.columns([4, 1])
            with c1: st.info(task)
            with c2:
                if st.button("تم ✅", key=task):
                    st.session_state.points += 30
                    st.session_state.xp += 25
                    if random.random() > 0.8: st.session_state.keys += 1
                    st.session_state.tasks_list.remove(task)
                    check_level()
                    st.rerun()

    with tabs[1]:
        st.subheader("اشترِ ما يجعل رحلتك أسهل")
        shop_cols = st.columns(2)
        with shop_cols[0]:
            st.markdown("🍎 **تفاحة الطاقة**")
            if st.button("10 نقاط"):
                if st.session_state.points >= 10:
                    st.session_state.points -= 10
                    st.session_state.pet_mood = "متحمس جداً!"
                    st.rerun()
        with shop_cols[1]:
            st.markdown("👕 **وشاح المحارب**")
            if st.button("100 نقطة"):
                if st.session_state.points >= 100:
                    st.session_state.points -= 100
                    st.session_state.inventory.append("وشاح المحارب")
                    st.rerun()

    with tabs[2]:
        st.subheader("الأبواب المغلقة")
        if st.session_state.keys > 0:
            st.warning(f"لديك {st.session_state.keys} مفاتيح. كل باب خلفه سر!")
            if st.button("🔓 افتح باباً غامضاً"):
                st.session_state.keys -= 1
                wisdom = random.choice(wisdom_pool)
                st.markdown(f"<div class='wisdom-box'>{wisdom}</div>", unsafe_allow_status=True)
        else:
            st.error("الأبواب مقفلة.. تحتاج لمفاتيح تحصل عليها من إنجاز المهام الصعبة.")

    with tabs[3]:
        st.subheader("دفتر مذكراتك الخاص")
        entry = st.text_area("كيف كان يومك؟ (لن يراه أحد)")
        if st.button("حفظ في الذاكرة"):
            if entry:
                st.session_state.diary.append({"date": time.strftime("%Y-%m-%d"), "text": entry})
                st.success("تم الحفظ!")
        
        for d in reversed(st.session_state.diary):
            with st.expander(f"ذكريات {d['date']}"):
                st.write(d['text'])

