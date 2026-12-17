import os

from locust import HttpUser, task, between


class FraudGuardUser(HttpUser):
    wait_time = between(0.5, 2.0)

    def on_start(self):
        # Read the raw key from the environment so it never gets committed to git.
        self.headers = {"X-API-Key": os.environ.get("FRAUDGUARD_API_KEY", "REPLACE-WITH-YOUR-RAW-API-KEY-FROM-WEEK-6")}
        self.payload = {
            "amount": 2667.70,
            "oldbalanceOrg": 18983.07,
            "newbalanceOrig": 0.0,
            "oldbalanceDest": 5474.90,
            "newbalanceDest": 8142.60,
        }

    @task
    def predict(self):
        self.client.post("/predict", json=self.payload, headers=self.headers)
