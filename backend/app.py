from __future__ import annotations

import hashlib
import os
from datetime import datetime, timezone

from flask import Flask, jsonify, request
from flask_cors import CORS


def _iso_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _confidence_from_bytes(data: bytes) -> float:
    # Deterministic "confidence" for demo/dev until a real model is wired in.
    digest = hashlib.sha256(data).digest()
    value = int.from_bytes(digest[:2], byteorder="big") / 65535.0  # 0..1
    return round(0.55 + (0.44 * value), 4)  # 0.55..0.99


def create_app() -> Flask:
    app = Flask(__name__)
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    @app.get("/api/health")
    def health():
        return jsonify({"ok": True, "time": _iso_now()})

    @app.post("/api/predict")
    def predict():
        if "image" not in request.files:
            return jsonify({"ok": False, "error": "Missing multipart field: image"}), 400

        file = request.files["image"]
        filename = file.filename or "image"
        data = file.read()
        if not data:
            return jsonify({"ok": False, "error": "Empty upload"}), 400

        # Placeholder label. Replace with real model inference.
        lowered = filename.lower()
        label = "ulcer" if ("ulcer" in lowered or "dfu" in lowered) else "normal"
        confidence = _confidence_from_bytes(data)

        return jsonify(
            {
                "ok": True,
                "prediction": {
                    "label": label,
                    "confidence": confidence,
                    "filename": filename,
                    "bytes": len(data),
                    "createdAt": _iso_now(),
                },
            }
        )

    return app


if __name__ == "__main__":
    app = create_app()
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "5000"))
    debug = os.getenv("FLASK_DEBUG", "1") == "1"
    app.run(host=host, port=port, debug=debug)

