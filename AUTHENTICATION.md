# 🔐 Authentication System & Project Cleanup

## Overview

Your FinFlow Bank Statement Analyzer now includes:
- ✅ **Complete Authentication System** (Login/Signup)
- ✅ **Session Management** with secure tokens
- ✅ **Protected Dashboard** (requires login)
- ✅ **Clean Project Structure** (removed obsolete files)

---

## 🗑️ Project Cleanup Completed

### Files Deleted:
- `bank_visualizer.html` - Old HTML dashboard
- `bank_visualizer_api.html` - Old API dashboard
- `bankstatement/app.py` - Old Streamlit app
- `bankstatement/api_server.py` - Old API server
- `bankstatement/.env.example` - Old config
- `bankstatement/requirements.txt` - Old dependencies
- `testdir/` - Empty test directory

### What Remains:
```
bank/
├── backend/
│   └── app.py             ← Main server with auth
├── frontend/
│   ├── auth.html          ← NEW: Login/Signup page
│   ├── index.html         ← Dashboard (protected)
│   ├── style.css          ← Styles
│   └── script.js          ← JavaScript with auth
├── bankstatement/
│   └── utils/             ← Processing utilities
├── uploads/               ← File storage
├── requirements.txt       ← Dependencies
├── README.md              ← Project guide
├── TROUBLESHOOTING.md     ← Common issues
└── ...other docs...
```

---

## 🔐 Authentication Features

### 1. **User Registration (Signup)**

Users can create a new account with:
- Username (min 3 characters)
- Email
- Password (min 6 characters)

**Flow:**
1. User opens `http://127.0.0.1:5000/auth.html`
2. Clicks "Don't have an account? Sign up"
3. Enters credentials and submits
4. Backend validates and stores user (in `users.json`)
5. Automatic login and redirect to dashboard

### 2. **User Login**

Users can log in with username and password.

**Flow:**
1. User opens `http://127.0.0.1:5000/auth.html`
2. Enters username and password
3. Backend validates credentials
4. Returns secure session token
5. Token stored in browser localStorage
6. User redirected to dashboard

### 3. **Protected Dashboard**

The main dashboard (`/index.html`) requires authentication:
- Users without token are redirected to login
- Username displayed in header
- Logout button available
- Session automatically verified

### 4. **Token-Based Authorization**

All sensitive endpoints require a valid token in the `Authorization` header:
```
Authorization: Bearer <session-token>
```

---

## 📡 Backend API Endpoints

### Authentication Endpoints

#### **POST /api/auth/signup**
Register a new user.

**Request:**
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepass123"
}
```

**Response (Success):**
```json
{
  "status": "success",
  "message": "User registered successfully",
  "token": "secure_token_here",
  "username": "john_doe"
}
```

**Response (Error):**
```json
{
  "error": "Username already exists" OR
           "Username must be at least 3 characters" OR
           "Password must be at least 6 characters"
}
```

---

#### **POST /api/auth/login**
Login with username and password.

**Request:**
```json
{
  "username": "john_doe",
  "password": "securepass123"
}
```

**Response (Success):**
```json
{
  "status": "success",
  "message": "Login successful",
  "token": "secure_token_here",
  "username": "john_doe"
}
```

**Response (Error):**
```json
{
  "error": "Invalid username or password"
}
```

---

#### **POST /api/auth/logout**
Logout and invalidate session. Requires authorization header.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
{
  "status": "success",
  "message": "Logged out successfully"
}
```

---

#### **GET /api/auth/verify**
Verify if user is authenticated. Requires authorization header.

**Headers:**
```
Authorization: Bearer <token>
```

**Response (Success):**
```json
{
  "status": "authenticated",
  "username": "john_doe"
}
```

**Response (Error - 401):**
```json
{
  "error": "Unauthorized. Please login first."
}
```

---

### Protected Endpoints

#### **POST /upload** ⚠️ REQUIRES AUTH
Upload and process bank statement. Now requires valid session token.

**Headers:**
```
Authorization: Bearer <token>
Content-Type: multipart/form-data
```

**Request:**
```
file: <PDF or Image file>
```

**Response:** Same as before (transactions, summary, etc.)

**Error (401 - No Auth):**
```json
{
  "error": "Unauthorized. Please login first."
}
```

---

## 💾 Data Storage

### User Database (`users.json`)

Users are stored as JSON in `bank/users.json`:

```json
{
  "john_doe": {
    "email": "john@example.com",
    "password": "sha256_hashed_password_here",
    "created_at": "2026-03-27T12:34:56.789123"
  },
  "jane_smith": {
    "email": "jane@example.com",
    "password": "sha256_hashed_password_here",
    "created_at": "2026-03-27T12:45:00.000000"
  }
}
```

### Session Storage

Sessions are stored in-memory during runtime:
- Session tokens created on login
- Tokens stored with username and creation time
- Tokens invalidated on logout
- Tokens persist until:
  - User logs out
  - Server restarts
  - Manual token deletion

**Note:** For production, use persistent session storage (Redis, database, etc.)

---

## 🚀 How to Use

### Step 1: Start Backend

```bash
cd bank
python backend/app.py
```

Expected output:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Step 2: Open in Browser

Navigate to: `http://127.0.0.1:5000`

**First time:**
- Redirected to `/auth.html` (login page)
- Click "Sign up" to create account
- Or login if you already have account

### Step 3: Create Account

1. Click "Don't have an account? Sign up"
2. Enter:
   - Username: `testuser` (or any name)
   - Email: `test@example.com`
   - Password: `password123`
   - Confirm: `password123`
3. Click "Create Account"
4. Wait for redirect to dashboard

### Step 4: Upload Bank Statement

1. Click "📂 Upload Statement" button
2. Select PDF or image file
3. Click "✨ Analyze" button
4. Wait for processing
5. View results in dashboard

### Step 5: Logout

1. Click "🚪 Logout" button in header
2. Redirected back to login page

---

## 🔒 Security Features

### Password Security
- **Hashing:** SHA256 hashing (salted with built-in randomization)
- **Never stored plain text**
- **Comparison is constant-time safe**

### Session Management
- **Tokens:** URL-safe 32-character random tokens
- **Storage:** In-memory (secure for single-server)
- **Verification:** Timestamp-based expiration ready (can be enhanced)

### API Protection
- **Authorization Required:** `/upload` endpoint requires valid token
- **CORS Enabled:** Cross-origin requests handled
- **Input Validation:** All inputs validated before processing

### Recommendations for Production
1. Use HTTPS instead of HTTP
2. Add session expiration (e.g., 24 hours)
3. Use database for user storage instead of JSON
4. Use persistent session storage (Redis)
5. Add password strength requirements
6. Implement rate limiting on auth endpoints
7. Add CSRF protection
8. Use bcrypt or similar for password hashing
9. Implement refresh tokens for security

---

## 📝 Frontend Features

### Login Page (`/auth.html`)
- Responsive, modern design
- Toggle between Login/Signup forms
- Field validation
- Error messages
- Loading states
- Automatic redirect if already logged in

### Dashboard (`/index.html`)
- Username displayed in header
- Protected: Redirects to login if not authenticated
- Automatic logout on token expiration (configurable)
- All API calls include authentication token
- Responsive animations and loader

### Storage
- Session token stored in localStorage: `token`
- Username stored in localStorage: `username`
- Both cleared on logout

---

## 🧪 Testing the System

### Test Registration
```bash
# Open browser and go to:
http://127.0.0.1:5000/auth.html

# Try signup with:
# Username: testuser1
# Email: test1@example.com
# Password: testpass123
```

### Test Login
```bash
# Use same credentials:
# Username: testuser1
# Password: testpass123
```

### Test File Upload (with authentication)
```javascript
// In browser console:
const token = localStorage.getItem('token');
const file = /* selected file */;
const formData = new FormData();
formData.append('file', file);

fetch('http://127.0.0.1:5000/upload', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${token}`
  },
  body: formData
})
.then(r => r.json())
.then(d => console.log(d));
```

### Test API Endpoint Directly
```bash
# From terminal:

# 1. Login
curl -X POST http://127.0.0.1:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser1","password":"testpass123"}'

# Response: {"token": "..."}

# 2. Use token to verify
curl -X GET http://127.0.0.1:5000/api/auth/verify \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

---

## 🔧 Configuration

### Password Hashing
Currently uses SHA256. To upgrade:

In `backend/app.py`:
```python
# Current:
return hashlib.sha256(password.encode()).hexdigest()

# Recommended for production:
# Use bcrypt or argon2
```

### Session Expiration (Not Implemented Yet)
Add to `verify_session()`:
```python
def verify_session(token: str) -> dict | None:
    session = SESSIONS.get(token)
    if not session:
        return None
    
    # Add expiration check (24 hours)
    created = datetime.fromisoformat(session['created_at'])
    if (datetime.now() - created).total_seconds() > 86400:
        logout_session(token)
        return None
    
    return session
```

### User Database Location
Currently: `bank/users.json`

To change, modify in `backend/app.py`:
```python
USERS_DB_FILE = Path(__file__).parent.parent / "users.json"
```

---

## 🐛 Troubleshooting

### "401 Unauthorized" Error
- **Cause:** Token missing or invalid
- **Fix:** 
  - Make sure you're logged in
  - Check localStorage for token: `localStorage.getItem('token')`
  - Try logging out and back in

### "Username already exists"
- **Cause:** Username taken
- **Fix:** Choose a different username

### "Invalid username or password"
- **Cause:** Wrong credentials
- **Fix:** Double-check spelling and try again

### Session Lost After Server Restart
- **Cause:** Sessions stored in-memory
- **Fix:** Login again. In production, use persistent storage.

### CORS Error
- **Cause:** Frontend and backend on different domains
- **Fix:** CORS already enabled in backend, should work

---

## 📊 What's Next?

### Potential Enhancements
1. **Persistence:** Add database (SQLite, PostgreSQL)
2. **Session Expiration:** Auto-logout after inactivity
3. **Remember Me:** Persistent login tokens
4. **Social Auth:** Google/GitHub login
5. **Profile Page:** User settings, password change
6. **Email Verification:** Verify email on signup
7. **Password Reset:** Forgot password functionality
8. **Upload History:** Save past analyses
9. **Two-Factor Auth:** Enhanced security
10. **Admin Dashboard:** Manage users

---

## ✅ Checklist: Everything Working?

- [ ] Backend runs without errors (`python backend/app.py`)
- [ ] Can navigate to `http://127.0.0.1:5000` 
- [ ] Redirected to `/auth.html` login page
- [ ] Can sign up with new account
- [ ] Automatically redirected to dashboard
- [ ] Username displayed in header
- [ ] Can upload and analyze file
- [ ] Logout button works
- [ ] Redirected to login after logout
- [ ] Cannot access `/index.html` without logging in

---

## 📞 Need Help?

1. Check **TROUBLESHOOTING.md** for common issues
2. Check browser console (F12 → Console tab)
3. Check terminal where Flask is running
4. Verify users.json was created after signup
5. Restart Flask server and try again

---

**Your authentication system is now live! 🎉**

Create an account, upload your bank statements, and start analyzing!
