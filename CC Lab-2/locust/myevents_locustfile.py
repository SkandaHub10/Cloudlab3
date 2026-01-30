from locust import HttpUser, task, constant_pacing

class MyEventsUser(HttpUser):
    # Exactly 1 request every 2 seconds per user
    wait_time = constant_pacing(2)

    def on_start(self):
        self.headers = {
            "Accept": "application/json",
            "User-Agent": "LocustLoadTest/1.0"
        }
        self.params = {
            "user": "locust_user"
        }

    @task
    def view_my_events(self):
        with self.client.get(
            "/my-events",
            params=self.params,
            headers=self.headers,
            name="GET /my-events",
            timeout=5,
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure(f"Status code: {response.status_code}")
            else:
                response.success()
