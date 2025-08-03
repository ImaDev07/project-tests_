import requests
import pytest
from src.app import BASE_URL


def test_get_posts_status_code():
    response = requests.get(f'{BASE_URL}/posts')
    assert response.status_code == 200

def test_get_posts_lst():
    response = requests.get(f'{BASE_URL}/posts')
    assert isinstance(response.json(), list)

def test_get_key():
    response = requests.get(f'{BASE_URL}/posts')
    post = response.json()[0]
    for field in ['userId', 'id', 'title', 'body']:
        assert field in post

def test_get_post_id1():
    response = requests.get(f'{BASE_URL}/posts/1')
    assert response.status_code == 200

def test_get_post_id2():
    response = requests.get(f'{BASE_URL}/posts/999999')
    assert response.status_code == 404

def test_create_post():
    data = {
        'title': 'заголовок поста',
        'body': 'текст поста',
        'userId': 1
    }
    response = requests.post(f'{BASE_URL}/posts', json=data)
    assert response.status_code == 201
    result = response.json()
    for key in data:
        assert result[key] == data[key]

@pytest.mark.parametrize('endpoint', ['/posts', '/users', '/comments'])
def test_endpoints_return_list(endpoint):
    response = requests.get(f'{BASE_URL}{endpoint}')
    assert response.status_code == 200
    assert isinstance(response.json(), list)
