# ============================================
# AOM CHAT - Instagram Clone App
# Built with Python & Streamlit
# Theme: AOM Orange
# ============================================

import streamlit as st
import pandas as pd
import numpy as np
import random
import string
import hashlib
import torch
import base64
from datetime import datetime, timedelta
from PIL import Image
import io
import os

# ============================================
# CONFIGURATION & THEME
# ============================================

st.set_page_config(
    page_title="AOM CHAT",
    page_icon="💚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# AOM CHAT Orange Theme Colors
THEME = {
    "primary": "#FF6B00",        # AOM Orange
    "primary_light": "#FF9E40", # Light Orange
    "primary_dark": "#E65100",  # Dark Orange
    "background": "#FAFAFA",    # Light Gray
    "card": "#FFFFFF",          # White
    "text_primary": "#212121",   # Dark Gray
    "text_secondary": "#757575", # Medium Gray
    "divider": "#E0E0E0",      # Divider
    "red": "#FF3D00",          # Like Red
    "blue": "#2196F3",         # Message Blue
    "success": "#4CAF50",      # Green
    "gradient": "linear-gradient(135deg, #FF6B00 0%, #FF9E40 100%)"
}

# ============================================
# CSS STYLING
# ============================================

def apply_theme():
    """Apply AOM CHAT Orange Theme CSS"""
    st.markdown(f"""
    <style>
    /* Main Background */
    .stApp {{
        background-color: {THEME['background']};
    }}
    
    /* Sidebar */
    [data-testid="stSidebar"] {{
        background-color: {THEME['card']};
        border-right: 1px solid {THEME['divider']};
    }}
    
    /* Buttons - Primary */
    div.stButton > button {{
        background: {THEME['gradient']};
        color: white;
        border: none;
        border-radius: 25px;
        padding: 8px 24px;
        font-weight: 600;
        transition: all 0.3s ease;
    }}
    
    div.stButton > button:hover {{
        background: {THEME['primary_dark']};
        transform: scale(1.02);
        box-shadow: 0 4px 15px rgba(255, 107, 0, 0.3);
    }}
    
    /* Text Inputs */
    .stTextInput > div > div > input {{
        background-color: {THEME['card']};
        border: 1px solid {THEME['divider']};
        border-radius: 12px;
        padding: 12px;
    }}
    
    .stTextInput > div > div > input:focus {{
        border-color: {THEME['primary']};
        box-shadow: 0 0 0 2px rgba(255, 107, 0, 0.2);
    }}
    
    /* Text Area */
    .stTextArea > div > div > textarea {{
        background-color: {THEME['card']};
        border: 1px solid {THEME['divider']};
        border-radius: 12px;
    }}
    
    /* Cards */
    .custom-card {{
        background-color: {THEME['card']};
        border-radius: 16px;
        padding: 20px;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
        margin-bottom: 20px;
    }}
    
    /* Post Card */
    .post-card {{
        background-color: {THEME['card']};
        border-radius: 0px;
        margin-bottom: 15px;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    }}
    
    /* Profile Card */
    .profile-card {{
        background-color: {THEME['card']};
        border-radius: 16px;
        padding: 25px;
        text-align: center;
        box-shadow: 0 2px 15px rgba(0, 0, 0, 0.08);
    }}
    
    /* Story Circle */
    .story-circle {{
        width: 70px;
        height: 70px;
        border-radius: 50%;
        padding: 3px;
        background: {THEME['gradient']};
        margin: 0 auto;
    }}
    
    .story-image {{
        width: 64px;
        height: 64px;
        border-radius: 50%;
        object-fit: cover;
    }}
    
    /* Navigation */
    .nav-button {{
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 12px 20px;
        border-radius: 12px;
        color: {THEME['text_primary']};
        background: transparent;
        cursor: pointer;
        transition: all 0.3s ease;
    }}
    
    .nav-button:hover, .nav-button.active {{
        background: {THEME['primary_light']}30;
        color: {THEME['primary']};
    }}
    
    /* Logo */
    .logo {{
        font-size: 28px;
        font-weight: 800;
        background: {THEME['gradient']};
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}
    
    /* Like Button */
    .like-button {{
        color: {THEME['text_primary']};
        cursor: pointer;
        transition: all 0.2s ease;
    }}
    
    .like-button.liked {{
        color: {THEME['red']};
        transform: scale(1.1);
    }}
    
    /* Stats */
    .stat-number {{
        font-size: 20px;
        font-weight: 700;
        color: {THEME['text_primary']};
    }}
    
    .stat-label {{
        font-size: 12px;
        color: {THEME['text_secondary']};
    }}
    
    /* Tabs */
    .stTabs > div > div > button {{
        background: transparent;
        color: {THEME['text_secondary']};
    }}
    
    .stTabs > div > div > button[data-selected="true"] {{
        color: {THEME['primary']};
        border-color: {THEME['primary']};
    }}
    
    /* Divider */
    hr {{
        border: none;
        height: 1px;
        background: {THEME['divider']};
        margin: 15px 0;
    }}
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {{
        width: 6px;
    }}
    
    ::-webkit-scrollbar-track {{
        background: transparent;
    }}
    
    ::-webkit-scrollbar-thumb {{
        background: {THEME['text_secondary']};
        border-radius: 3px;
    }}
    
    /* Badge */
    .badge {{
        background: {THEME['red']};
        color: white;
        border-radius: 50%;
        padding: 2px 6px;
        font-size: 10px;
    }}
    
    /* Emoji */
    .emoji-button {{
        font-size: 24px;
        cursor: pointer;
        transition: transform 0.2s ease;
    }}
    
    .emoji-button:hover {{
        transform: scale(1.2);
    }}
    
    /* Search Bar */
    .search-bar {{
        background: {THEME['background']};
        border-radius: 25px;
        padding: 10px 20px;
        border: 1px solid {THEME['divider']};
    }}
    </style>
    """, unsafe_allow_html=True)

# ============================================
# DATABASE MANAGEMENT
# ============================================

class Database:
    """Simple JSON-based database using Streamlit session state"""
    
    @staticmethod
    def init_session():
        """Initialize session state variables"""
        if 'users' not in st.session_state:
            st.session_state['users'] = {
                'admin': {
                    'username': 'admin',
                    'password': hashlib.sha256('admin123'.encode()).hexdigest(),
                    'email': 'admin@aomchat.com',
                    'full_name': 'AOM Admin',
                    'bio': 'Welcome to AOM CHAT! 🎉',
                    'posts': 0,
                    'followers': 1250,
                    'following': 450,
                    'website': 'https://aomchat.com'
                }
            }
        
        if 'posts' not in st.session_state:
            st.session_state['posts'] = [
                {
                    'id': '1',
                    'user_id': 'admin',
                    'username': 'admin',
                    'image': 'https://picsum.photos/800/800?random=1',
                    'caption': '🎉 Welcome to AOM CHAT! The best photo sharing app with AOM Orange theme! 💛',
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
                    'caption': 'Beautiful sunset 🌅 #photography #nature',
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
                    'caption': 'Morning vibes ☕️✨',
                    'likes': 156,
                    'comments': [],
                    'time': datetime.now() - timedelta(days=1),
                    'liked_by': []
                }
            ]
        
        if 'stories' not in st.session_state:
            st.session_state['stories'] = [
                {'user_id': 'admin', 'username': 'admin', 'image': f'https://picsum.photos/200/200?random={i}', 'time': datetime.now()} 
                for i in range(1, 8)
            ]
        
        if 'current_user' not in st.session_state:
            st.session_state['current_user'] = None
        
        if 'notifications' not in st.session_state:
            st.session_state['notifications'] = [
                {'type': 'like', 'user': 'john_smith', 'post_id': '1', 'time': datetime.now() - timedelta(minutes=30)},
                {'type': 'follow', 'user': 'sarah_jane', 'time': datetime.now() - timedelta(hours=1)},
                {'type': 'comment', 'user': 'mike_wilson', 'post_id': '2', 'time': datetime.now() - timedelta(hours=2)}
            ]
    
    @staticmethod
    def get_user(username):
        """Get user by username"""
        return st.session_state['users'].get(username)
    
    @staticmethod
    def create_user(username, password, email, full_name):
        """Create new user"""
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
        """Verify user login credentials"""
        user = st.session_state['users'].get(username)
        if user:
            password_hash = hashlib.sha256(password.encode()).hexdigest()
            return user['password'] == password_hash
        return False
    
    @staticmethod
    def get_posts():
        """Get all posts"""
        return st.session_state['posts']
    
    @staticmethod
    def add_post(user_id, image, caption):
        """Add new post"""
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
        """Like/unlike a post"""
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
        """Get all stories"""
        return st.session_state['stories']

# Initialize database
Database.init_session()

# ============================================
# HELPER FUNCTIONS
# ============================================

def hash_password(password):
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def time_ago(dt):
    """Convert datetime to time ago string"""
    diff = datetime.now() - dt
    
    if diff.days > 365:
        return f"{diff.days // 365}y ago"
    elif diff.days > 30:
        return f"{diff.days // 30}mo ago"
    elif diff.days > 0:
        return f"{diff.days}d ago"
    elif diff.seconds > 3600:
        return f"{diff.seconds // 3600}h ago"
    elif diff.seconds > 60:
        return f"{diff.seconds // 60}m ago"
    else:
        return "Just now"

def generate_placeholder_image(text, width=800, height=800):
    """Generate a placeholder image with text"""
    # Using picsum for random images
    return f"https://picsum.photos/{width}/{height}?random={random.randint(1,1000)}"

def format_number(num):
    """Format large numbers (1000 -> 1K)"""
    if num >= 1000000:
        return f"{num/1000000:.1f}M"
    elif num >= 1000:
        return f"{num/1000:.1f}K"
    return str(num)

# ============================================
# COMPONENT FUNCTIONS
# ============================================

def render_header():
    """Render main header/navigation bar"""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col1:
        st.markdown('<div class="logo">AOM CHAT</div>', unsafe_allow_html=True)
    
    with col2:
        search = st.text_input("", placeholder="🔍 Search", key="search_input")
    
    with col3:
        col_a, col_b, col_c, col_d = st.columns(4)
        
        with col_a:
            st.markdown("🏠")
        with col_b:
            st.markdown("💬")
        with col_c:
            st.markdown("❤️")
        with col_d:
            if st.session_state['current_user']:
                if st.button("👤", key="profile_btn"):
                    st.session_state['page'] = 'profile'

def render_sidebar():
    """Render sidebar navigation"""
    st.markdown("---")
    
    # User Info
    if st.session_state['current_user']:
        user = Database.get_user(st.session_state['current_user'])
        
        st.markdown(f"""
        <div style="text-align: center; padding: 20px;">
            <div class="story-circle">
                <img src="https://ui-avatars.com/api/?name={user['username']}&background=FF6B00&color=fff&size=128" 
                     style="width: 64px; height: 64px; border-radius: 50%;">
            </div>
            <h3 style="margin: 10px 0 5px;">@{user['username']}</h3>
            <p style="color: {THEME['text_secondary']}; margin: 0;">{user['full_name']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Navigation Menu
        menu_options = {
            'home': '🏠 Home',
            'explore': '🔍 Explore',
            'create': '➕ Create Post',
            'notifications': '🔔 Notifications',
            'profile': '👤 Profile',
            'settings': '⚙️ Settings'
        }
        
        for key, label in menu_options.items():
            if st.button(label, key=f"nav_{key}", use_container_width=True):
                st.session_state['page'] = key
        
        st.markdown("---")
        
        # Logout
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state['current_user'] = None
            st.session_state['page'] = 'login'
            st.rerun()
    
    else:
        st.markdown("### Welcome to AOM CHAT!")
        st.markdown("Please log in to continue.")

def render_stories():
    """Render Instagram-style stories"""
    stories = Database.get_stories()
    
    st.markdown('<div class="custom-card">', unsafe
