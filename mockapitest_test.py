
import requests

BASE_URL = "https://68db5ba223ebc87faa32b47e.mockapi.io/fah"

@pytest.fixture
def created_user():
    # สร้าง user
    response = requests.post(BASE_URL, json={'name': 'fah'})
    assert response.status_code == 201
    data = response.json()
    yield data  # ส่ง user data กลับไปใช้ใน test
    # ลบ user หลังจบ test
    requests.delete(f"{BASE_URL}/{data['id']}")

def test_create_user(created_user):
    assert 'id' in created_user
    assert created_user['name'] == 'fah'
    assert int(created_user['id']) > 0

def test_get_user(created_user):
    response = requests.get(f"{BASE_URL}/{created_user['id']}")
    assert response.status_code == 200
    data = response.json()
    assert data['id'] == created_user['id']
    assert data['name'] == 'fah'

def test_delete_user(created_user):
    response = requests.delete(f"{BASE_URL}/{created_user['id']}")
    assert response.status_code == 200
    # ยืนยันว่าหลังลบไปแล้ว หาไม่เจอ
    response = requests.get(f"{BASE_URL}/{created_user['id']}")
    assert response.status_code == 404
