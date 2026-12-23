import base64
from pathlib import Path

import httpx


ALLURE_URL = "http://localhost:5050/allure-docker-service"
PROJECT_ID = "default"
RESULTS_DIR = Path("allure-results")


def send_allure_results() -> None:
    files = list(RESULTS_DIR.iterdir())

    results = []

    for file_path in files:
        if not file_path.is_file():
            continue

        content = base64.b64encode(file_path.read_bytes()).decode("utf-8")

        results.append({
            "file_name": file_path.name,
            "content_base64": content,
        })

    if not results:
        raise RuntimeError("Папка allure-results пустая!")

    print(f"Отправляем файлов: {len(results)}")

    with httpx.Client(base_url=ALLURE_URL, timeout=60) as client:
        response = client.post(
            "/send-results",
            params={"project_id": PROJECT_ID},
            json={"results": results},
        )

        response.raise_for_status()
        print("Результаты успешно отправлены!")
        print(response.json())

        report_response = client.get(
            "/generate-report",
            params={"project_id": PROJECT_ID},
        )

        report_response.raise_for_status()
        print("Allure Report успешно сгенерирован!")
        print(report_response.json())


if __name__ == "__main__":
    send_allure_results()