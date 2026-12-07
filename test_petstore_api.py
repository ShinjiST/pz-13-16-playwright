import random
from playwright.sync_api import sync_playwright


def test_pet_crud_lifecycle():
    pet_id = random.randint(100000, 999999)
    print(f"\nПочинаємо тест для котика з ID: {pet_id}")

    with sync_playwright() as p:
        api = p.request.new_context(
            base_url="https://petstore.swagger.io/v2/",
            extra_http_headers={
                "Accept": "application/json",
                "Content-Type": "application/json",
            },
        )

        # 1. CREATE (POST) - Створюємо
        create_res = api.post(
            "pet",
            data={
                "id": pet_id,
                "name": "QA-Student-Cat",
                "status": "available",
            },
        )
        assert create_res.ok
        created_pet = create_res.json()
        assert created_pet["name"] == "QA-Student-Cat"
        print("OK: Котик успішно створений!")

        # 2. READ (GET) - Перевіряємо, чи він дійсно є в базі
        get_res = api.get(f"pet/{pet_id}")
        assert get_res.status == 200
        fetched_pet = get_res.json()
        assert fetched_pet["id"] == pet_id
        print("OK: Котик успішно знайдений у базі!")

        # 3. DELETE (DELETE) - Видаляємо
        delete_res = api.delete(f"pet/{pet_id}")
        assert delete_res.status == 200
        print("OK: Котик успішно видалений!")

        # 4. VERIFY DELETED (GET) - Перевіряємо, що його більше немає
        verify_res = api.get(f"pet/{pet_id}")
        assert verify_res.status == 404
        print("OK: Перевірка підтвердила: котика більше немає (404 Not Found).")

        api.dispose()
        