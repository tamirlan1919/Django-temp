from rest_framework import permissions

def is_post_author(user, post):
    if not user or not user.is_authenticated:
        return False

    return bool(post.author_id and post.author.user_id  == user.id)

class IsAuthorOrStaffReadOnly(permissions.BasePermission):

    def has_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return is_post_author(request.user, obj) or request.user.is_staff