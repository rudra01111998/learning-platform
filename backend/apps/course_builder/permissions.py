"""Course-builder permissions.

Phase 1 allows any logged-in learner to create a draft path so Dushyant can
test dynamic paths. Before public launch, restrict this to builder/admin roles.
"""
from rest_framework.permissions import IsAuthenticated


class CanBuildCourse(IsAuthenticated):
    pass
