from fastapi.testclient import TestClient
from main_23 import app

client = TestClient(app) #testclient is used to simulate API

#Test home API
def test_home():
    response = client.get("/")
    #Status code check
    assert response.status_code == 200 #assert check krta h ki aapko expected result mile.
    #Response data check
    assert response.json() == {"message":"meoww"}

#Test add API
def test_add():
    response = client.get("/add?a=5&b=3")

    assert response.status_code == 200
    assert response.json() == {"result":8}
