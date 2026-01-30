from locust import HttpUser, task, constant_pacing

class EventsUser(HttpUser):
    # Each user sends exactly 1 request every 2 seconds
    wait_time = constant_pacing(2)

    def on_start(self):
        # Runs once per user (good for auth, setup, etc.)
        self.headers = {
            "Accept": "application/json",
            "User-Agent": "LocustLoadTest/1.0"
        }
        self.params = {
            "user": "locust_user"
        }

    @task(1)
    def view_events(self):
        with self.client.get(
            "/events",
            params=self.params,
            headers=self.headers,
            name="GET /events",
            timeout=5,
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure(f"Failed with {response.status_code}")
            else:
                response.success()
