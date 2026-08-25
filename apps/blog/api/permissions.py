from rest_framework import permissions


def is_post_author(user, post):
    if not user or not user.is_authenticated:
        return False

    return bool(post.author and post.author.user_id == user.id)


class IsAuthorOrStaffReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_authenticated)

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return is_post_author(request.user, obj) or request.user.is_staff



class IsManager(permissions.BasePermission):
    def has_permission(self, request, view):
        return (
                request.user.is_authenticated
                and request.user.groups.filter(name="Managers").exists()
        )


class IsTeach(permissions.BasePermission):
    def has_permission(self, request, view):
        return (
                request.user.is_authenticated
                and request.user.groups.filter(name="Teach").exists()
        )
