# API Separation - User vs Admin APIs

## Overview
The APIs have been separated into two distinct categories:

1. **USER APIs** - `/api/user/` - For regular users (registration, login, profile)
2. **ADMIN APIs** - `/api/admin/` - For administrators only (user management)

---

## 🔵 USER APIs (`/api/user/`)

### Public Endpoints (No Authentication Required)

#### 1. Register User
- **URL:** `POST /api/user/register/`
- **Purpose:** Create a new user account
- **Access:** Public - Anyone can register
- **Returns:** User details + authentication token

#### 2. Login
- **URL:** `POST /api/user/login/`
- **Purpose:** Authenticate user and get token
- **Access:** Public - Any registered user
- **Returns:** Authentication token + user details

### Authenticated User Endpoints

#### 3. Get Own Profile
- **URL:** `GET /api/user/profile/?user_id=<id>`
- **Purpose:** View your own profile information
- **Access:** Authenticated users only
- **Note:** In production, automatically uses authenticated user's token

#### 4. Update Own Profile
- **URL:** `PUT /api/user/profile/update/`
- **Purpose:** Update your own profile (first_name, last_name, email)
- **Access:** Authenticated users only
- **Allowed Fields:** first_name, last_name, email
- **Restrictions:** Users cannot change their own active status or admin privileges

---

## 🔴 ADMIN APIs (`/api/admin/`)

**All endpoints require administrator privileges (is_staff=True or is_superuser=True)**

### User Management

#### 1. List All Users
- **URL:** `GET /api/admin/users/`
- **Purpose:** Get complete list of all users in the system
- **Access:** Admin only
- **Returns:** Array of all users with details (id, username, email, is_active, is_staff, date_joined)

#### 2. View User Details
- **URL:** `GET /api/admin/users/<user_id>/`
- **Purpose:** Get detailed information about any specific user
- **Access:** Admin only
- **Returns:** Complete user information including last_login, token status

#### 3. Delete User
- **URL:** `DELETE /api/admin/users/<user_id>/delete/`
- **Purpose:** Permanently delete a user account
- **Access:** Admin only
- **Warning:** This action cannot be undone!

#### 4. Deactivate User
- **URL:** `POST /api/admin/users/<user_id>/deactivate/`
- **Purpose:** Deactivate user account (set is_active=False)
- **Access:** Admin only
- **Effect:** User cannot login but data is preserved

#### 5. Activate User
- **URL:** `POST /api/admin/users/<user_id>/activate/`
- **Purpose:** Activate user account (set is_active=True)
- **Access:** Admin only
- **Effect:** Restores access for deactivated users

---

## 🔧 Changes Made

### File Structure
```
student/
├── views.py              # All view classes (user + admin)
├── urls.py               # USER API routes (/api/user/)
├── admin_urls.py         # ADMIN API routes (/api/admin/) [NEW]
└── serializers.py        # UserSerializer

school/
└── urls.py               # Main URL config (updated)
```

### What Changed

1. **Created New User-Facing Views:**
   - `UserProfileView` - Get own profile
   - `UserUpdateProfileView` - Update own profile

2. **Created New Admin Views:**
   - `AdminListUsersView` - List all users
   - `AdminUserDetailView` - View specific user
   - `AdminDeleteUserView` - Delete user
   - `AdminDeactivateUserView` - Deactivate user
   - `AdminActivateUserView` - Activate user

3. **URL Routing:**
   - User APIs: `/api/user/` → `student/urls.py`
   - Admin APIs: `/api/admin/` → `student/admin_urls.py`

4. **Old Endpoints (Now Replaced):**
   - ❌ `/api/student/register/` → ✅ `/api/user/register/`
   - ❌ `/api/student/login/` → ✅ `/api/user/login/`
   - ❌ `/api/student/getdata/<id>/` → ✅ `/api/user/profile/` + `/api/admin/users/<id>/`
   - ❌ `/api/student/deletedata/<id>/` → ✅ `/api/admin/users/<id>/delete/`
   - ❌ `/api/student/deactivate/<id>/` → ✅ `/api/admin/users/<id>/deactivate/`
   - ❌ `/api/student/activate/<id>/` → ✅ `/api/admin/users/<id>/activate/`

---

## 🔐 Security Considerations

### Current State (Development)
- All endpoints use `permission_classes = [AllowAny]` for testing
- Comments indicate where to change to proper permissions

### Production Recommendations
1. **User Profile Endpoints:**
   - Change to `permission_classes = [IsAuthenticated]`
   - Remove `user_id` parameter, use `request.user` automatically

2. **Admin Endpoints:**
   - Change to `permission_classes = [IsAdminUser]`
   - This checks `user.is_staff=True` or `user.is_superuser=True`

3. **Authentication:**
   - Use Token authentication: `Authorization: Token <your_token>`
   - Tokens are generated on registration and login

---

## 📖 Swagger Documentation

- **URL:** http://127.0.0.1:8000/swagger/
- **Updated Title:** "User & Admin API v2"
- **Description:** Clearly shows separation between user and admin endpoints
- All endpoints have detailed documentation with:
  - Operation summaries
  - Request/response examples
  - Authentication requirements
  - Parameter descriptions

---

## 🧪 Testing

### Test User APIs
```bash
# Register new user
POST /api/user/register/
Body: {"first_name": "John", "last_name": "Doe", "email": "john@example.com", "password": "pass123"}

# Login
POST /api/user/login/
Body: {"username": "john@example.com", "password": "pass123"}

# Get own profile (with user_id for demo)
GET /api/user/profile/?user_id=1

# Update profile
PUT /api/user/profile/update/
Body: {"user_id": 1, "first_name": "Johnny"}
```

### Test Admin APIs
```bash
# List all users
GET /api/admin/users/

# View specific user
GET /api/admin/users/5/

# Deactivate user
POST /api/admin/users/5/deactivate/

# Activate user
POST /api/admin/users/5/activate/

# Delete user
DELETE /api/admin/users/5/delete/
```

---

## ✅ Benefits of Separation

1. **Clear Responsibility:** User vs Admin operations are distinct
2. **Better Security:** Easy to apply different permission levels
3. **Improved Documentation:** Swagger clearly shows who can access what
4. **Scalability:** Easy to add more user or admin endpoints
5. **Maintainability:** Cleaner code organization
6. **URL Clarity:** `/api/user/` vs `/api/admin/` immediately shows purpose

---

## 📝 Next Steps

1. **Test all endpoints** in Swagger UI to verify functionality
2. **Update permissions** to IsAuthenticated/IsAdminUser when moving to production
3. **Add more user features** like change password, forgot password
4. **Add more admin features** like bulk operations, user statistics
5. **Implement proper authentication flow** in frontend applications
