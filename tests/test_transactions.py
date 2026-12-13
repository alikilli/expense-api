NEW_TRANSACTION = {"amount": 12.50, "category": "food", "date": "2026-12-12", "note": "lunch"}


def test_create_and_list_own_transaction(client, make_user):
    headers = make_user()
    created = client.post("/transactions", json=NEW_TRANSACTION, headers=headers)
    assert created.status_code == 201
    assert created.json()["category"] == "food"

    listed = client.get("/transactions", headers=headers)
    assert listed.status_code == 200
    assert len(listed.json()) == 1


def test_transactions_need_login(client):
    assert client.get("/transactions").status_code == 401
    assert client.post("/transactions", json=NEW_TRANSACTION).status_code == 401


def test_create_with_missing_field(client, make_user):
    headers = make_user()
    response = client.post("/transactions", json={"amount": 5, "date": "2026-12-12"}, headers=headers)
    assert response.status_code == 422


def test_create_with_bad_date(client, make_user):
    headers = make_user()
    bad = {**NEW_TRANSACTION, "date": "not-a-date"}
    assert client.post("/transactions", json=bad, headers=headers).status_code == 422


def test_cannot_read_another_users_transaction(client, make_user):
    alice = make_user("alice@example.com")
    bob = make_user("bob@example.com")
    transaction_id = client.post("/transactions", json=NEW_TRANSACTION, headers=alice).json()["id"]

    response = client.get(f"/transactions/{transaction_id}", headers=bob)
    assert response.status_code == 404


def test_list_only_shows_own_transactions(client, make_user):
    alice = make_user("alice@example.com")
    bob = make_user("bob@example.com")
    client.post("/transactions", json=NEW_TRANSACTION, headers=alice)

    assert client.get("/transactions", headers=bob).json() == []


def test_cannot_update_another_users_transaction(client, make_user):
    alice = make_user("alice@example.com")
    bob = make_user("bob@example.com")
    transaction_id = client.post("/transactions", json=NEW_TRANSACTION, headers=alice).json()["id"]

    response = client.patch(f"/transactions/{transaction_id}", json={"category": "hacked"}, headers=bob)
    assert response.status_code == 404
    # and alices data really is unchanged
    original = client.get(f"/transactions/{transaction_id}", headers=alice).json()
    assert original["category"] == "food"


def test_cannot_delete_another_users_transaction(client, make_user):
    alice = make_user("alice@example.com")
    bob = make_user("bob@example.com")
    transaction_id = client.post("/transactions", json=NEW_TRANSACTION, headers=alice).json()["id"]

    assert client.delete(f"/transactions/{transaction_id}", headers=bob).status_code == 404
    # still there for alice
    assert client.get(f"/transactions/{transaction_id}", headers=alice).status_code == 200


def test_update_own_transaction(client, make_user):
    headers = make_user()
    transaction_id = client.post("/transactions", json=NEW_TRANSACTION, headers=headers).json()["id"]

    response = client.patch(f"/transactions/{transaction_id}", json={"category": "travel"}, headers=headers)
    assert response.status_code == 200
    assert response.json()["category"] == "travel"
    # fields we didnt send stay the same
    assert response.json()["note"] == "lunch"


def test_delete_own_transaction(client, make_user):
    headers = make_user()
    transaction_id = client.post("/transactions", json=NEW_TRANSACTION, headers=headers).json()["id"]

    assert client.delete(f"/transactions/{transaction_id}", headers=headers).status_code == 204
    assert client.get(f"/transactions/{transaction_id}", headers=headers).status_code == 404
