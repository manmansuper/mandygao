# Source excerpt for portfolio review; not a standalone application.
def _save_greeting(self, args):
        first = args.get("first", "").strip()
        second = args.get("second", "").strip()
        if not first or not second:
            return {"error": "first 和 second 都不能为空"}
        # 双保险：既看标记，也重新校验实际内容
        if not self.checked_ok:
            return {"error": "还没通过 check_claims，不能保存。先校验，ok=true 再来。"}
        blocks = guards.blocked(first + "\n" + second)
        if blocks:
            return {"error": "内容仍有硬伤：" + "；".join(blocks)}

        company = args.get("company", "未知公司")
        title = args.get("title", "未知岗位")
        direction = args.get("direction", "")
        meta = args.get("meta") or {}
        gid = self.store.save_greeting(company, title, direction, first, second, meta)

        safe = re.sub(r"[^\w\u4e00-\u9fa5-]+", "_", f"{company}_{title}")[:40]
        path = self.outbox / f"{time.strftime('%m%d')}-{safe}.md"
        path.write_text(
            f"# {company} · {title}\n\n方向：{direction}\n\n## 首条\n\n{first}\n\n## 第二段\n\n{second}\n",
            encoding="utf-8")
        return {"greeting_id": gid, "path": str(path)}
