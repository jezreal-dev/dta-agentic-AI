# eComMART Seller Agent (`projects/seller-agent/`)

The **Seller Agent** acts as a virtual storefront assistant for independent suppliers on eComMART.

## Modules & Progression
1. **Week 2 — [`counter_offer.py`](counter_offer.py):** Story 2.2 negotiation guardrail enforcing supplier floor prices (`NFR-03`) and out-of-stock protection (`AC-3` / `NFR-02`).
2. **Week 3 — [`mini_agent_tool.py`](mini_agent_tool.py):** Deterministic order & delivery tool (`get_product`, `check_delivery`, `get_discount_rate`, `process_order`) with `is_nan()` and `safe_eval_price()` input validation.
3. **Week 5 — [`catalog_db.py`](catalog_db.py):** SQLite-backed `ProductCatalog` application providing persistent agent memory and parameterized CRUD operations.
4. **Week 6 — [`ecommart_notify/`](ecommart_notify/):** Modular, production-structured low-stock notifier with `config.py`, `stock_alert.py`, `anthropic_client.py`, `.env.example`, `requirements.txt`, and `pytest` unit tests (`tests/`).

## Running Tools & Tests
```bash
python3 projects/seller-agent/counter_offer.py
python3 projects/seller-agent/mini_agent_tool.py
python3 projects/seller-agent/ecommart_notify/main.py
pytest projects/seller-agent/ecommart_notify/tests/
```
