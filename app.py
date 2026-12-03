from flask import Flask, jsonify

from controllers.controllers import ALL_BLUEPRINTS

app = Flask(__name__)

for bp in ALL_BLUEPRINTS:
    app.register_blueprint(bp)


@app.get("/")
def home():
    return jsonify(
        {
            "message": "Gym DB API",
            "endpoints": {
                "CRUD": [
                    "/api/business-hours",
                    "/api/services",
                    "/api/exercise-machines",
                    "/api/trainers",
                    "/api/trainer-working-hours",
                    "/api/subscriptions",
                    "/api/subscriptions-services",
                    "/api/customers",
                    "/api/programs",
                    "/api/program-details",
                ],
                "M:1": [
                    "/api/subscriptions/with-customers",
                    "/api/trainers/with-working-hours",
                ],
                "M:M": [
                    "/api/subscriptions/with-services",
                    "/api/programs/with-machines",
                ],
            },
        }
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)
