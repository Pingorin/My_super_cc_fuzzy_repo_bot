import os
import re

# Helper for ID parsing
id_pattern = re.compile(r'^-?\d+$')

# --- MANDATORY VARIABLES ---
API_ID = int(os.environ.get("API_ID", "20638104")) 
API_HASH = os.environ.get("API_HASH", "6c884690ca85d39a4c5ad7c15b194e42")
BOT_TOKEN = os.environ.get("BOT_TOKEN", "9187011364:AAE8ESnrg4fUZ4u8jbnqEiwO8RpEYgkGZQI")

# 🔥 NAYA FEATURE: Redirect Search Results to Another Bot (Bot B)
# Yahan Bot B (File Store Bot) ka username daalein bina '@' lagaye. E.g., "MyMovieFileBot"
FILE_STORE_BOT = os.environ.get("FILE_STORE_BOT", "File_Store_Mov_2_bot")

TMDB_API_KEY = os.environ.get("TMDB_API_KEY", "9e1353ccc623e71f80262309cda5cdfb") # Default Test Key

# --- DATABASE SETTINGS ---
DATABASE_URI = os.environ.get("DATABASE_URI", "mongodb+srv://Angel5:Angel5@cluster0.57php1j.mongodb.net/?retryWrites=true&w=majority&minPoolSize=1&maxPoolSize=20")

# 🔥 NEW: MULTI-DATABASE ARCHITECTURE SETTINGS 🔥
# Jab DB 1 full ho jaye, toh host (Render/Heroku) ke variables me inki link daal dena
DATABASE_URI_2 = os.environ.get("DATABASE_URI_2", "mongodb+srv://Fairy6:Fairy6@cluster0.wz1botc.mongodb.net/?retryWrites=true&w=majority&minPoolSize=1&maxPoolSize=20")
DATABASE_URI_3 = os.environ.get("DATABASE_URI_3", "mongodb+srv://Rupensel7:Rupensel7@cluster0.m8llntj.mongodb.net/?retryWrites=true&w=majority&minPoolSize=1&maxPoolSize=20")
INDEX_DB = int(os.environ.get("INDEX_DB", "3")) # Default DB 1 (Changeable via /setindex command)

DATABASE_NAME = os.environ.get("DATABASE_NAME", "Cluster0")
COLLECTION_NAME = os.environ.get('COLLECTION_NAME', 'Telegram_files')
USER_DB_URI = os.environ.get("USER_DB_URI", "mongodb+srv://fogg34:fogg34@cluster0.cw0957m.mongodb.net/?retryWrites=true&w=majority&minPoolSize=1&maxPoolSize=20")
if not USER_DB_URI:
    USER_DB_URI = DATABASE_URI
  
# --- GENERAL SETTINGS ---
# 🔥 FIX: Ab Admin IDs bina environment variable ke bhi perfectly work karegi
ADMINS_STR = os.environ.get("ADMINS", "7245547751") # Yahan "" ke andar default admin IDs dal sakte hain space se separate karke (e.g., "123456789 987654321")
ADMINS = [int(i) for i in ADMINS_STR.split()] if ADMINS_STR else []

LOG_CHANNEL = int(os.environ.get("LOG_CHANNEL", "-1003474604893")) 
PORT = int(os.environ.get("PORT", "8080"))
CHANNELS = [int(ch) for ch in os.environ.get("CHANNELS", "0").split()] if os.environ.get("CHANNELS") else []

# Yahan -1001234567890 ki jagah apna asli Channel ID daalein
TARGET_CHANNEL_ID = int(os.environ.get("TARGET_CHANNEL_ID", "-1003916242875"))

# 👇 NAYA FEATURE: Streaming ke liye Bin Channel (Apne Database Channel ki ID daalein)
BIN_CHANNEL = int(os.environ.get("BIN_CHANNEL", "-1003754378434"))

# 🌟 AUTO-POSTER SETTINGS 🌟
# Channel jahan TMDB se movie posters auto-post honge
updates_channel_env = os.environ.get("UPDATES_CHANNEL", "")
UPDATES_CHANNEL = int(updates_channel_env) if updates_channel_env and id_pattern.search(updates_channel_env) else None

# Agar Auto-poster dusre bot se chalwana hai, toh uska token yahan dalein. Main bot se chalwana ho toh khali chhod dein.
POSTER_BOT_TOKEN = os.environ.get("POSTER_BOT_TOKEN", "")

# ✅ SITE URL (REQUIRED FOR SITE MODE)
# Render/Heroku users must set this in Environment Variables (e.g., https://my-app.onrender.com)
# Do not add a trailing slash (/) at the end.
SITE_URL = os.environ.get("SITE_URL", "")

# --- VERIFICATION SETTINGS ---
IS_VERIFY = os.environ.get("IS_VERIFY", "True").lower() in ["true", "yes", "1"]
VERIFY_TIME = int(os.environ.get("VERIFY_TIME", 43200)) # 20 Min
VERIFY_GAP1 = int(os.environ.get("VERIFY_GAP1", 0))  # 5 Min
VERIFY_GAP2 = int(os.environ.get("VERIFY_GAP2", 0))  # 5 Min

# --- SHORTENER SETTINGS ---
SHORTLINK_URL_1 = os.environ.get("SHORTLINK_URL_1", "shortxlinks.com")
SHORTLINK_API_1 = os.environ.get("SHORTLINK_API_1", "7c480930494be0edb7e546125c35d79840d5146b")

SHORTLINK_URL_2 = os.environ.get("SHORTLINK_URL_2", "softurl.in")
SHORTLINK_API_2 = os.environ.get("SHORTLINK_API_2", "613ce973446725bfe2bf909b320c7a1e84c4bdc8")

SHORTLINK_URL_3 = os.environ.get("SHORTLINK_URL_3", "")
SHORTLINK_API_3 = os.environ.get("SHORTLINK_API_3", "")

# --- FSUB CHANNELS ---
# Slot 1 (Request FSub)
auth_channel = os.environ.get('AUTH_CHANNEL', '-1002973707894') 
AUTH_CHANNEL = int(auth_channel) if auth_channel and id_pattern.search(auth_channel) else None

# Slot 2 (Request FSub)
auth_channel_2 = os.environ.get('AUTH_CHANNEL_2', '')
AUTH_CHANNEL_2 = int(auth_channel_2) if auth_channel_2 and id_pattern.search(auth_channel_2) else None

# Slot 3 (Normal FSub)
auth_channel_3 = os.environ.get('AUTH_CHANNEL_3', '-1002240357174')
AUTH_CHANNEL_3 = int(auth_channel_3) if auth_channel_3 and id_pattern.search(auth_channel_3) else None

# Slot 4 (Post-Verify FSub)
auth_channel_4 = os.environ.get('AUTH_CHANNEL_4', '-1003096749834')
AUTH_CHANNEL_4 = int(auth_channel_4) if auth_channel_4 and id_pattern.search(auth_channel_4) else None
AUTH_CHANNEL_4_TEXT = os.environ.get('AUTH_CHANNEL_4_TEXT', '✅ Join Final Channel')

# --- OTHER SETTINGS ---
USE_CAPTION_FILTER = os.environ.get("USE_CAPTION_FILTER", "True").lower() in ["true", "yes", "1"]
MONGODB_TIMEOUT = 300 # 5 Minutes

# --- SEARCH SETTINGS ---
PM_SEARCH = os.environ.get("PM_SEARCH", "False").lower() in ["true", "yes", "1"]

# 👇 NAYA VARIABLE: Group Search Control Ke Liye (Default True)
GROUP_SEARCH = os.environ.get("GROUP_SEARCH", "True").lower() in ["true", "yes", "1"]

# ==============================================================================
# 💳 PAYMENT & CONTACT SETTINGS (NEW)
# ==============================================================================
# Apna UPI ID yahan dalein
MERCHANT_UPI_ID = os.environ.get("MERCHANT_UPI_ID", "anujain5678@axl") 

# Group/Channel link jahan user screenshot bhejega
PAYMENT_SUPPORT_LINK = os.environ.get("PAYMENT_SUPPORT_LINK", "https://t.me/ramSitaam") 

# Owner se custom plan baat karne ka link
CONTACT_OWNER_LINK = os.environ.get("CONTACT_OWNER_LINK", "https://t.me/ramSitaam") 

# Agar aapko custom QR code photo lagani hai (URL), warna bot auto generate karega
CUSTOM_QR_URL = os.environ.get("CUSTOM_QR_URL", "AgACAgUAAxkBAAIBsWn3WAXRQW2cQP_c7vQXoKdp1XNyAAIfEmsb563AV4n-hIXiAAFnQAAIAQADAgADeQAHHgQ")
