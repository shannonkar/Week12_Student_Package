"""CSC 5930/9010  Week 12  Deployment checkpoint: the GROUP file.  Edit this file and REPORT.md (and deploy/).

Run  python selfcheck.py  any time. Unfinished TODOs show as 'not yet', never as a crash.
Do NOT edit toyserve.py, shop.py or selfcheck.py: the TA re-runs your files next to pristine copies of those.
"""
import shop as _shop                      # provided; used by TODO 6

# ---- WHO YOU ARE (4 or 5 members). Roles: Serving lead, Cost and cloud lead, Model lead, Reliability lead,
#      Demo and integration lead. With 4 members, one person holds both Reliability and Demo.
GROUP_NAME = "Group ?"
GROUP = [("Your Name", "Serving lead"), ("Name 2", "Cost and cloud lead"), ("Name 3", "Model lead"), ("Name 4", "Reliability lead"), ("Name 5", "Demo and integration lead")]

# ---- PART B: your serving configuration for the toy server (see toyserve.py). Change it, run
#      `python toyserve.py`, and look for a config that meets the targets at 10 and 100 users on as few GPUs as you can.
CONFIG = {"batching": "static", "max_batch": 8, "prefix_cache": False, "weight_bits": 16, "kv_bits": 16, "replicas": 1}

# ---- PART D/B: your decision, as numbers. The self-check recomputes your claimed cost from these.
CHOICE = {
    "model_class": None,                  # "8B", "32B", "70B" or "hosted"
    "model_name": "",                     # free text: which model, which version
    "harness_pass_rate": None,            # YOUR Week 11 harness pass rate for this model at full precision, e.g. 0.88
    "environment": None,                  # "laptop", "hosted_api", "gpu_cloud" or "hyperscaler"
    "fallback_environment": None,         # a different one from the list above
    "gpu_price_hr": None,                 # $ per GPU-hour if you chose gpu_cloud or hyperscaler (check a live page)
    "api_price_in_per_m": None,           # $ per million input tokens if you chose hosted_api
    "api_price_out_per_m": None,          # $ per million output tokens
    "price_date_checked": "",             # "2026-11-24": the day you looked the prices up
    "price_source": "",                   # the URL or page name you used
    "expected_tasks_per_month": None,     # your honest estimate for your project, e.g. 10000
    "expected_gpu_utilization": None,     # average busy fraction if you run GPUs, e.g. 0.25
    "claimed_cost_per_1k_tasks": None,    # the number you put in the memo; must match the recomputation within 15%
}

# ======================= PART A: serving math (20 points) =======================
def kv_bytes_per_token(layers=32, kv_heads=8, head_dim=128, nbytes=2):
    """TODO 1. Bytes of KV cache for ONE token: 2 (K and V) x layers x KV heads x head size x bytes per number.
    Hint: Llama-3-8B-like defaults give 131,072 (128 KiB)."""
    raise NotImplementedError("TODO 1")

def max_users(ctx, hbm_gb=80, weights_gb=16, reserve=0.10, kv_bytes=131072):
    """TODO 2. How many requests, each holding `ctx` tokens of KV cache, fit on the GPU?
    free memory = hbm_gb x 1e9 x (1 - reserve) - weights_gb x 1e9;  answer = whole requests (round down).
    Hint: ctx=8192 on the defaults gives 52 (slide 13)."""
    raise NotImplementedError("TODO 2")

def api_cost_per_1k_tasks(prompt_tokens, cached_tokens, out_tokens, price_in, price_out, cache_discount=0.10):
    """TODO 3. Dollars for 1,000 tasks on a hosted API. Prices are $ per MILLION tokens. Per task:
    (prompt_tokens - cached_tokens) at price_in, plus cached_tokens at price_in x cache_discount, plus out_tokens at price_out.
    Hint: (62400, 55000, 1800, 3, 15) gives 65.70; with cached_tokens=0 it gives 214.20."""
    raise NotImplementedError("TODO 3")

def gpu_cost_per_1k_tasks(price_per_hr, replicas, tasks_per_hour_capacity, utilization):
    """TODO 4. Dollars for 1,000 tasks on GPUs you rent: you pay for every GPU-hour whether or not it is busy.
    cost per hour = price_per_hr x replicas;  tasks served per hour = tasks_per_hour_capacity x utilization (0 to 1).
    Hint: (3.99, 1, 9000, 0.5) gives about 0.89."""
    raise NotImplementedError("TODO 4")

def breakeven_tasks_per_month(gpu_price_hr, replicas, api_cost_per_1k, hours=720):
    """TODO 5. Tasks per month above which an always-on GPU deployment is cheaper than the API.
    GPU bill = gpu_price_hr x replicas x hours;  API cost per task = api_cost_per_1k / 1000.  Hint: (3.99, 1, 65.70) is about 43,700."""
    raise NotImplementedError("TODO 5")

# ======================= PART C: reliability (idempotency) =======================
def make_key(run_id, step):
    """TODO 6a. A key that names the INTENDED action, not the attempt: built from the run and the step.
    The same run and step must always give the same key; a different step must give a different key; never use the clock."""
    raise NotImplementedError("TODO 6a")

def place_order(shop, book, qty, idem_key=None):
    """TODO 6b. The server side of an idempotent order. If idem_key is given and shop.results already holds it,
    return the stored order id and charge nothing. Otherwise charge (shop.charge), store the result under the key
    (if there is one) and return the order id. Without a key, behave like a plain charge."""
    raise NotImplementedError("TODO 6b")
