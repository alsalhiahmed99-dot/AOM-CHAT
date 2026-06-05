# ============================================
# AOM CHAT - Instagram Clone App
# Built with Python & Streamlit
# Theme: AOM Orange
# ============================================

import streamlit as st
import random
import hashlib
from datetime import datetime, timedelta

# ============================================
# CONFIGURATION
# ============================================

st.set_page_config(
    page_title="AOM CHAT",
    page_icon="💚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# AOM CHAT Theme Colors
PRIMARY = "#FF6B00"
PRIMARY_LIGHT = "#FF9E40"
PRIMARY_DARK = "#E65100"
BACKGROUND = "#FAFAFA"
CARD = "#FFFFFF"
TEXT_PRIMARY = "#212121"
TEXT_SECONDARY = "#757575"
DIVIDER = "#E0E0E0"
RED = "#FF3D00"
BLUE = "#2196F3"

# ============================================
# CSS STYLING
# ============================================

def apply_theme():
    css = """
    <style>
    .stApp {background-color: #FAFAFA;}
    [data-testid="stSidebar"] {background-color: #FFFFFF; border-right: 1px solid #E0E0E0;}
    div.stButton > button {
        background: linear-gradient(135deg, #FF6B00 0%, #FF9E40 100%);
        color: white; border: none; border-radius: 25px;
        padding: 8px 24px; font-weight: 600;
    }
    div.stButton > button:hover {
        background: #E65100; transform: scale(1.02);
    }
    .stTextInput > div > div > input {
        background-color: #FFFFFF; border: 1px solid #E0E0E0; border-radius: 12px;
    }
    .custom-card {
        background-color: #FFFFFF; border-radius: 16px;
        padding: 20px; box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }
    .post-card {
        background-color: #FFFFFF; border-radius: 0px;
        margin-bottom: 15px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    }
    .logo {
        font-size: 28px; font-weight: 800;
        background: linear-gradient(135deg, #FF6B00 0%, #FF9E40 100%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }
    .story-circle {
        width: 70px; height: 70px; border-radius: 50%;
        padding: 3px; background: linear-gradient(135deg, #FF6B00 0%, #FF9E40 100%);
        margin: 0 auto;
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

# ============================================
# DATABASE
# ============================================

class Database:
    @staticmethod
    def init():
        if 'users' not in st.session_state:
            st.session_state['users'] = {
                'admin': {
                    'username': 'admin',
                    'password': hashlib.sha256('admin123'.encode()).hexdigest(),
                    'email': 'admin@aomchat.com',
                    'full_name': 'AOM Admin',
                    'bio': 'Welcome to AOM CHAT!',
                    'posts': 3,
                    'followers': 1250,
                    'following': 450,
                    'website': 'aomchat.com'
                }
            }
        
        if 'posts' not in st.session_state:
            st.session_state['posts'] = [
                {
                    'id': '1',
                    'user_id': 'admin',
                    'username': 'admin',
                    'image': 'https://picsum.photos/800/800?random=1',
                    'caption': '🎉 Welcome to AOM CHAT! The best photo sharing app! 💛',
                    'likes': 234,
                    'comments': [],
                    'time': datetime.now() - timedelta(hours=2),
                    'liked_by': []
                },
                {
                    'id': '2',
                    'user_id': 'admin',
                    'username': 'admin',
                    'image': 'https://picsum.photos/800/800?random=2',
                    'caption': 'Beautiful sunset 🌅',
                    'likes': 189,
                    'comments': [],
                    'time': datetime.now() - timedelta(hours=5),
                    'liked_by': []
                },
                {
                    'id': '3',
                    'user_id': 'admin',
                    'username': 'admin',
                    'image': 'https://picsum.photos/800/800?random=3',
                    'caption': 'Morning vibes ☕️',
                    'likes': 156,
                    'comments': [],
                    'time': datetime.now() - timedelta(days=1),
                    'liked_by': []
                }
            ]
        
        if 'stories' not in st.session_state:
            st.session_state['stories'] = [
                {'username': 'admin', 'image': 'https://picsum.photos/200/200?random=' + str(i)}
                for i in range(1, 8)
            ]
        
        if 'current_user' not in st.session_state:
            st.session_state['current_user'] = None
        
        if 'page' not in st.session_state:
            st.session_state['page'] = 'home'

    @staticmethod
    def get_user(username):
        return st.session_state['users'].get(username)

    @staticmethod
    def create_user(username, password, email, full_name):
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        st.session_state['users'][username] = {
            'username': username,
            'password': password_hash,
            'email': email,
            'full_name': full_name,
            'bio': 'New to AOM CHAT!',
            'posts': 0,
            'followers': 0,
            'following': 0,
            'website': ''
        }
        return True

    @staticmethod
    def verify_login(username, password):
        user = st.session_state['users'].get(username)
        if user:
            return user['password'] == hashlib.sha256(password.encode()).hexdigest()
        return False

    @staticmethod
    def get_posts():
        return st.session_state['posts']

    @staticmethod
    def add_post(user_id, image, caption):
        user = st.session_state['users'].get(user_id)
        if not user:
            return False
        post = {
            'id': str(datetime.now().timestamp()),
            'user_id': user_id,
            'username': user_id,
            'image': image,
            'caption': caption,
            'likes': 0,
            'comments': [],
            'time': datetime.now(),
            'liked_by': []
        }
        st.session_state['posts'].insert(0, post)
        user['posts'] += 1
        return True

    @staticmethod
    def like_post(post_id, username):
        for post in st.session_state['posts']:
            if post['id'] == post_id:
                if username in post['liked_by']:
                    post['liked_by'].remove(username)
                    post['likes'] -= 1
                else:
                    post['liked_by'].append(username)
                    post['likes'] += 1
                return True
        return False

    @staticmethod
    def get_stories():
        return st.session_state['stories']

# Initialize database
Database.init()

# ============================================
# HELPER FUNCTIONS
# ============================================

def time_ago(dt):
    diff = datetime.now() - dt
    if diff.days > 365:
        return str(diff.days // 365) + "y"
    elif diff.days > 30:
        return str(diff.days // 30) + "mo"
    elif diff.days > 0:
        return str(diff.days) + "d"
    elif diff.seconds > 3600:
        return str(diff.seconds // 3600) + "h"
    elif diff.seconds > 60:
        return str(diff.seconds // 60) + "m"
    else:
        return "Now"

def format_number(num):
    if num >= 1000000:
        return f"{num/1000000:.1f}M"
    elif num >= 1000:
        return f"{num/1000:.1f}K"
    return str(num)

# ============================================
# PAGES
# ============================================

def login_page():
    apply_theme()
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<div class="logo" style="text-align:center;margin:40px 0;">AOM CHAT</div>', 
                    unsafe_allow_html=True)
        
        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", key="login_pass")
        
        if st.button("Log In", use_container_width=True):
            if Database.verify_login(username, password):
                st.session_state['current_user'] = username
                st.session_state['page'] = 'home'
                st.rerun()
            else:
                st.error("Invalid username or password")
        
        st.markdown("---")
        if st.button("Create New Account", use_container_width=True):
            st.session_state['page'] = 'register'
            st.rerun()

def register_page():
    apply_theme()
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<div class="logo" style="text-align:center;margin:30px 0;">Create Account</div>', 
                    unsafe_allow_html=True)
        
        new_user = st.text_input("Username", key="reg_user")
        email = st.text_input("Email", key="reg_email")
        full_name = st.text_input("Full Name", key="reg_name")
        new_pass = st.text_input("Password", type="password", key="reg_pass")
        confirm_pass = st.text_input("Confirm Password", type="password", key="reg_confirm")
        
        if st.button("Sign Up", use_container_width=True):
            if new_pass != confirm_pass:
                st.error("Passwords don't match!")
            elif new_user in st.session_state['users']:
                st.error("Username already exists!")
            elif new_user and new_pass:
                Database.create_user(new_user, new_pass, email, full_name)
                st.session_state['current_user'] = new_user
                st.session_state['page'] = 'home'
                st.rerun()
            else:
                st.error("Please fill all fields!")
        
        st.markdown("---")
        if st.button("Already have an account? Log In", use_container_width=True):
            st.session_state['page'] = 'login'
            st.rerun()

def home_page():
    apply_theme()
    
    st.markdown("---")
    
    # Stories Section
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    stories = Database.get_stories()
    cols = st.columns(7)
    for i, story in enumerate(stories):
        with cols[i]:
            st.markdown(f"""
            <div style="text-align:center;">
                <div class="story-circle">
                    <img src="{story['image']}" style="width:60px;height:60px;border-radius:50%;object-fit:cover;">
                </div>
                <p style="font-size:12px;margin-top:5px;">{story['username'][:8]}</p>
            </div>
            """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Posts Section
    posts = Database.get_posts()
    current_user = st.session_state['current_user']
    
    for post in posts:
        with st.container():
            st.markdown('<div class="post-card">', unsafe_allow_html=True)
            
            # Header
            col_h1, col_h2, col_h3 = st.columns([1, 10, 1])
            with col_h1:
                st.markdown(f"""
                <img src="https://ui-avatars.com/api/?name={post['username']}&background=FF6B00&color=fff" 
                       style="width:40px;height:40px;border-radius:50%;">
                """, unsafe_allow_html=True)
            with col_h2:
                st.markdown(f"**{post['username']}**")
            with col_h3:
                st.markdown("•••")
            
            # Image
            st.image(post['image'], use_container_width=True)
            
            # Actions
            col_a1, col_a2, col_a3, col_a4 = st.columns([1, 1, 1, 7])
            with col_a1:
                liked = current_user in post['liked_by'] if current_user else False
                btn_text = "❤️" if liked else "🤍"
                if st.button(btn_text, key=f"like_{post['id']}"):
                    if current_user:
                        Database.like_post(post['id'], current_user)
                        st.rerun()
            with col_a2:
                st.button("💬", key=f"comment_{post['id']}")
            with col_a3:
                st.button("📤", key=f"share_{post['id']}")
            
            # Likes Count
            st.markdown(f"**{format_number(post['likes'])} likes**")
            
            # Caption
            st.markdown(f"**{post['username']}** {post['caption']}")
            
            # Time
            st.markdown(f"<span style='color:#757575;font-size:12px;'>{time_ago(post['time'])}</span>", 
                       unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)
            st.markdown("---")

def create_post_page():
    apply_theme()
    
    st.markdown('<div class="logo">Create Post</div>', unsafe_allow_html=True)
    st.markdown("---")
    
    image_options = [
        "https://picsum.photos/800/800?random=10",
        "https://picsum.photos/800/800?random=11",
        "https://picsum.photos/800/800?random=12",
        "https://picsum.photos/800/800?random=13"
    ]
    
    selected_image = st.selectbox(
        "Select Image",
        image_options,
        format_func=lambda x: "📷 Image " + x.split("=")[-1]
    )
    st.image(selected_image, width=300)
    
    caption = st.text_area("Write a caption...", height=100, key="new_caption")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Cancel", use_container_width=True):
            st.session_state['page'] = 'home'
            st.rerun()
    with col2:
        if st.button("Share", use_container_width=True):
            if selected_image or caption:
                Database.add_post(st.session_state['current_user'], selected_image, caption)
                st.session_state['page'] = 'home'
                st.success("Posted successfully!")
                st.rerun()

def profile_page():
    apply_theme()
    user = Database.get_user(st.session_state['current_user'])
    
    st.markdown(f"""
    <div class="custom-card" style="text-align:center;">
        <img src="https://ui-avatars.com/api/?name={user['username']}&background=FF6B00&color=fff&size=150" 
             style="width:100px;height:100px;border-radius:50%;">
        <h2>@{user['username']}</h2>
        <p>{user['full_name']}</p>
        <p style="color:#757575;">{user['bio']}</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"<div style='text-align:center;'><h3>{user['posts']}</h3><p>Posts</p></div>", 
                   unsafe_allow_html=True)
    with col2:
        st.markdown(f"<div style='text-align:center;'><h3>{format_number(user['followers'])}</h3><p>Followers</p></div>", 
                   unsafe_allow_html=True)
    with col3:
        st.markdown(f"<div style='text-align:center;'><h3>{format_number(user['following'])}</h3><p>Following</p></div>", 
                   unsafe_allow_html=True)
    
    st.markdown("---")
    
    if st.button("Edit Profile", use_container_width=True):
        st.session_state['page'] = 'edit_profile'
        st.rerun()

def edit_profile_page():
    apply_theme()
    user = Database.get_user(st.session_state['current_user'])
    
    st.markdown('<div class="logo">Edit Profile</div>', unsafe_allow_html=True)
    st.markdown("---")
    
    new_username = st.text_input("Username", value=user['username'])
    new_full_name = st.text_input("Full Name", value=user['full_name'])
    new_bio = st.text_area("Bio", value=user['bio'])
    new_website = st.text_input("Website", value=user.get('website', ''))
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Cancel", use_container_width=True):
            st.session_state['page'] = 'profile'
            st.rerun()
    with col2:
        if st.button("Save", use_container_width=True):
            user['username'] = new_username
            user['full_name'] = new_full_name
            user['bio'] = new_bio
            user['website'] = new_website
            st.session_state['users'][new_username] = user
            st.session_state['page'] = 'profile'
            st.success("Profile updated!")
            st.rerun()

def main():
    apply_theme
