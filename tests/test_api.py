from app import app

client = app.test_client()

def test_add():

    response = client.post("/calculate",json={
        "num1":5,
        "num2":3,
        "operation":"add"
    })

    assert response.json["result"] == 8


def test_subtract():

    response = client.post("/calculate",json={
        "num1":10,
        "num2":4,
        "operation":"subtract"
    })

    assert response.json["result"] == 6