from rest_framework import permissions


class IsOwner(permissions.BasePermission):
    """Object-level permission that only allows the owner of a post to
    view, update, or delete it.

    Read-only "safe" methods (GET/HEAD/OPTIONS) are still restricted to the
    owner here (rather than being opened up to everyone) because the
    requirement is that users may only *access* their own posts, not just
    modify them. Listing is further scoped to the current user's posts in
    the view's ``get_queryset``.
    """

    def has_object_permission(self, request, view, obj):
        return obj.author_id == request.user.id
