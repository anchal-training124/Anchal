---
applyTo: "backend/**/*.py"
---

# Backend instructions

- Follow PEP 8 and type public function parameters and return values where practical.
- Keep route definitions and HTTP validation in `backend/app/main.py`, domain behavior in `backend/app/services/`, and response schemas in `backend/app/models.py`.
- Use FastAPI response models for product endpoints. Return framework-standard HTTP errors with appropriate status codes.
- Preserve case-insensitive search normalization, active-product filtering, exact ID lookup behavior, and the low-stock threshold contract.
- Keep service functions deterministic and avoid hidden global side effects. Product data is in memory unless a persistence design is explicitly approved.
- Validate boundary inputs and preserve Pydantic constraints for positive prices and non-negative stock.
- Test API behavior through `fastapi.testclient.TestClient`, including success, invalid input, and not-found cases as relevant.
- Run backend tests from `backend/`: `pytest`.
