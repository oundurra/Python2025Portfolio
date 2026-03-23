import pytest
from django.contrib.auth import get_user_model

@pytest.mark.django_db
def test_get_user():
    users = get_user_model().objects.all()
    assert users.count() == 0
