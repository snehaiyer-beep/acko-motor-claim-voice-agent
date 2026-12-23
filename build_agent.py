"""Create or update the Acko claim agent in Bolna from prompt.md and tools.json.

Reads secrets from .env: BOLNA_API_KEY, MESA_CLASS_KEY, and optionally
AGENT_ID (set it to update instead of create).
"""
import copy
import json
import os
import pathlib
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).parent
BASE = "https://api.bolna.ai"
TEMPLATE_NAME = "CareFirst Clinic"  # practice agent: voice, STT, LLM and telephony settings
AGENT_NAME = "Acko Motor Claims"
WELCOME = ("Hi, thank you for calling आको claims, I'm here to help. "
           "Would you like to talk in English or Hindi? आप हिंदी में भी बात कर सकते हैं।")

env = dict(line.split("=", 1) for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines() if "=" in line)
if os.environ.get("BREAK_CLASS_KEY"):  # eval case 16: force a 401, then rebuild without it
    env["MESA_CLASS_KEY"] = "wrong-key"


def api(method, path, body=None):
    request = urllib.request.Request(
        BASE + path, method=method,
        data=json.dumps(body).encode() if body else None,
        headers={"Authorization": f"Bearer {env['BOLNA_API_KEY']}",
                 "Content-Type": "application/json", "User-Agent": "agent-build-script"})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        sys.exit(f"{method} {path} failed: {error.code} {error.read().decode()[:2000]}")


def build_tools():
    tools, params = [], {}
    for spec in json.loads((ROOT / "tools.json").read_text(encoding="utf-8")):
        value = spec.pop("value")
        value["api_token"] = value["api_token"].replace("<CLASS_KEY>", env["MESA_CLASS_KEY"])
        if value["method"] == "POST":
            value["headers"] = {"Content-Type": "application/json"}
        tools.append(spec)
        params[spec["name"]] = value
    return {"tools": tools, "tools_params": params}


# Handoff is simulated: the agent states the reason, hangs up, and the call is logged with a summary.
HANG_UP_WHEN = ("End the call only if the assistant's latest message says it is transferring the caller to the claims team, "
                "or says goodbye after the caller said they need nothing else.")
prompt = (ROOT / "prompt.md").read_text(encoding="utf-8")

template = next(a for a in api("GET", "/v2/agent/all") if a["agent_name"] == TEMPLATE_NAME)
task = copy.deepcopy(template["tasks"][0])
task["tools_config"]["api_tools"] = build_tools()
# Wait longer before ending a turn (dates were cut off) and ignore quieter noise.
task["tools_config"]["transcriber"]["bolna_config"] = {"silence_duration_ms": 650, "vad_threshold": 0.6}
task["tools_config"]["llm_agent"]["llm_config"].update(max_tokens=300, temperature=0.1)
task["task_config"].update(call_terminate=420, hangup_after_silence=35,
                           discard_pre_welcome_utterance=True,  # the mic can hear our own greeting
                           trigger_user_online_message_after=18,
                           number_of_words_for_interruption=3,
                           check_user_online_message="I'm still here, take your time.",
                           hangup_after_LLMCall=True, call_cancellation_prompt=HANG_UP_WHEN)

body = {
    "agent_config": {"agent_name": AGENT_NAME, "agent_welcome_message": WELCOME,
                     "call_summary_enabled": True, "tasks": [task]},
    "agent_prompts": {"task_1": {"system_prompt": prompt}},
}
agent_id = env.get("AGENT_ID")
result = api("PUT", f"/v2/agent/{agent_id}", body) if agent_id else api("POST", "/v2/agent", body)
print(json.dumps(result))
