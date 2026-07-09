import pytest
from sqlalchemy.orm import Session
from src.main.api.db.crud.user_crud import UserCrudDb as User


@pytest.mark.api
class TestUserLogin:
    def test_admin_login(self, api_manager, admin_login_request):
        response = api_manager.admin_steps.login_user(admin_login_request)

        assert admin_login_request.username == response.user.username
        assert response.user.role == "ROLE_ADMIN"

    def test_user_login(self, api_manager, create_user_request, db_session: Session):
        response = api_manager.admin_steps.login_user(create_user_request)

        assert response.user.username == create_user_request.username
        assert response.user.role == "ROLE_USER"

        user_from_db = User.get_user_by_username(db_session, create_user_request.username)
        assert user_from_db.username == create_user_request.username, 'Залогиненного пользователя нет в бд'
        assert user_from_db.role == "ROLE_USER", 'Роль пользователя в БД не соответствует ожидаемой'