import bcrypt
from enum import Enum

class UserPermission(Enum):
    ADMIN = "ADMIN"
    VIEWER = "VIEWER"
    EDITOR = "EDITOR"
    REPORTS_MANAGER = "REPORTS_MANAGER"
    USER_MANAGER = "USER_MANAGER"
    PRODUCT_MANAGER = "PRODUCT_MANAGER"
    ORDER_PROCESSOR = "ORDER_PROCESSOR"
    GUEST = "GUEST"
    SUPPORT_AGENT = "SUPPORT_AGENT"
    ANALYST = "ANALYST"

class User:
    def __init__(self, username: str, password: str, permissions: list[str | UserPermission] = None):
        if not username:
            raise ValueError("نام کاربری نمی‌تواند خالی باشد.")
        
        self.username = username
        self._hashed_password = self._hash_password(password)
        
        self.access_permissions: set[UserPermission] = set() 
        if permissions:
            for perm_input in permissions:
                if isinstance(perm_input, str):
                    try:
                        enum_perm = UserPermission[perm_input.upper()]
                        self.access_permissions.add(enum_perm)
                    except KeyError:
                        print(f"هشدار: مجوز '{perm_input}' نامعتبر است و نادیده گرفته شد.")
                elif isinstance(perm_input, UserPermission):
                    self.access_permissions.add(perm_input)
                else:
                    print(f"هشدار: نوع داده مجوز '{perm_input}' نامعتبر است و نادیده گرفته شد.")

    def _hash_password(self, password: str) -> bytes:
        hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        return hashed

    def check_password(self, password: str) -> bool:
        return bcrypt.checkpw(password.encode('utf-8'), self._hashed_password)

    def _get_enum_permission(self, permission_input: str | UserPermission) -> UserPermission | None:
        if isinstance(permission_input, str):
            try:
                return UserPermission[permission_input.upper()]
            except KeyError:
                return None
        elif isinstance(permission_input, UserPermission):
            return permission_input
        return None

    def add_permission(self, permission: str | UserPermission):
        perm_enum = self._get_enum_permission(permission)
        if perm_enum:
            self.access_permissions.add(perm_enum)
        else:
            print(f"مجوز '{permission}' نامعتبر است و اضافه نشد.")

    def remove_permission(self, permission: str | UserPermission):
        perm_enum = self._get_enum_permission(permission)
        if perm_enum and perm_enum in self.access_permissions:
            self.access_permissions.remove(perm_enum)
        else:
            print(f"مجوز '{permission}' در لیست دسترسی‌های کاربر نیست یا نامعتبر است.")

    def has_permission(self, permission: str | UserPermission) -> bool:
        perm_enum = self._get_enum_permission(permission)
        if perm_enum:
            return perm_enum in self.access_permissions
        return False

    def get_permissions(self) -> set[UserPermission]:
        return self.access_permissions

    def __repr__(self):
        """
        نمایش شیء کاربر به شکلی خوانا برای توسعه‌دهندگان.
        """
        # نمایش اعضای Enum به صورت string برای خوانایی بهتر
        return f"User(username='{self.username}', permissions={[p.value for p in self.access_permissions]})"

# --- مثال استفاده ---
if __name__ == "__main__":
    # ایجاد یک کاربر جدید با استفاده از رشته‌ها
    user1 = User("ali.ahmadi", "MySecurePass123", ["VIEWER", "REPORTS_MANAGER"])
    