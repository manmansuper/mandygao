# Source excerpt for portfolio review; not a standalone application.
def run_agent(jd_text, llm, box, max_steps=10, verbose=True):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"这是招聘 JD：\n\n{jd_text[:3000]}"},
    ]
    trace = []
    for step in range(1, max_steps + 1):
        msg = llm.chat(messages, box.schemas)
        messages.append(msg)
        calls = msg.get("tool_calls") or []
        if verbose and msg.get("content"):
            print(f"  [{step}] {msg['content'].strip()[:120]}")
        if not calls:
            return msg.get("content", ""), trace
        for c in calls:
            name = c["function"]["name"]
            raw = c["function"]["arguments"]
            result = box.call(name, raw)
            trace.append({"step": step, "tool": name, "args": raw, "result": result})
            if verbose:
                print(f"  [{step}] → {name}({raw[:70]})  {_summarize(name, result)}")
            messages.append({"role": "tool", "tool_call_id": c["id"],
                             "content": json.dumps(result, ensure_ascii=False)})
    return None, trace
