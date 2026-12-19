"""Agent-led discovery, primary-source verification, and research-value selection."""
from __future__ import annotations

from datetime import datetime
import hashlib
import ipaddress
import json
from pathlib import Path
import re
import socket
import subprocess
import sys
from urllib.parse import parse_qsl, urlencode, urljoin, urlsplit, urlunsplit

from bs4 import BeautifulSoup
import requests

from codex_client import CodexClient, CodexError


def obj(properties):
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}


STR = {"type": "string"}
STRINGS = {"type": "array", "items": STR}
DISCOVERY_SCHEMA = obj({
    "research_summary": STR,
    "candidates": {"type": "array", "items": obj({
        "title": STR, "source_url": STR, "pdf_url": STR, "abstract": STR,
        "authors": STRINGS, "published": STR, "updated": STR,
        "work_type": {"type": "string", "enum": ["paper", "technical_report", "technical_article", "announcement"]},
        "discovery_urls": STRINGS, "connection": STR, "verification_basis": STR,
    })},
    "coverage": {"type": "array", "items": obj({
        "lane": STR, "status": {"type": "string", "enum": ["searched_with_hits", "searched_no_hits", "blocked", "unavailable", "not_attempted"]},
        "queries": STRINGS, "evidence_urls": STRINGS, "limitations": STR,
    })},
    "axis_coverage": {"type": "array", "items": obj({
        "axis": STR, "queries": STRINGS, "reason": STR,
    })},
})
VALUE_SCHEMA = obj({"papers": {"type": "array", "items": obj({
    "id": STR, "research_quality": {"type": "number"},
    "method_inspiration": {"type": "number"}, "field_fit": {"type": "number"},
    "tags": STRINGS,
    "recommendation": {"type": "string", "enum": ["strong", "worth_reading", "watch", "skip"]},
    "role": {"type": "string", "enum": ["core", "cross_domain_inspiration"]},
    "changed_dimension": {"type": "string", "enum": ["input_representation", "training_objective", "inference_execution", "feedback_evaluation", "unclear"]},
    "reason": STR, "transferable_mechanism": STR, "experiment_idea": STR,
    "evidence_caveat": STR,
})}})


def load_profile(root: Path) -> dict:
    profile = json.loads((root / "scripts/codex_research_profile.json").read_text(encoding="utf-8"))
    if not profile.get("axes") or not profile.get("source_lanes"):
        raise ValueError("研究兴趣与来源配置为空。")
    return profile


def canonical_url(value: str) -> str:
    parsed = urlsplit(value.strip())
    if parsed.scheme not in ("http", "https") or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("只接受公开 HTTP(S) 来源链接。")
    host = parsed.hostname.lower()
    if (host in ("localhost", "localhost.localdomain") or host.endswith((".local", ".internal", ".lan"))
            or "." not in host or parsed.port not in (None, 80, 443)):
        raise ValueError("不接受本地或非标准端口来源链接。")
    try:
        if not ipaddress.ip_address(host).is_global:
            raise ValueError("不接受私有地址来源。")
    except ValueError:
        # Domain names are resolved and checked separately before network requests.
        if re.fullmatch(r"[\d.:]+", host):
            raise
    query = [(k, v) for k, v in parse_qsl(parsed.query, keep_blank_values=True)
             if not k.lower().startswith("utm_") and k.lower() not in ("fbclid", "gclid", "ref", "source")]
    return urlunsplit((parsed.scheme, parsed.netloc.lower(), parsed.path.rstrip("/"), urlencode(query), ""))


def is_social(url: str) -> bool:
    host = (urlsplit(url).hostname or "").lower()
    return any(host == domain or host.endswith("." + domain) for domain in (
        "x.com", "twitter.com", "xiaohongshu.com", "xhslink.com", "reddit.com", "weibo.com",
        "mp.weixin.qq.com"))


def title_key(value: str) -> str:
    return re.sub(r"[^\w]", "", value.lower(), flags=re.UNICODE)


def url_identity(value: str) -> str:
    try:
        url = canonical_url(value)
    except (TypeError, ValueError):
        return ""
    parsed = urlsplit(url)
    host = (parsed.hostname or "").lower()
    path = parsed.path.strip("/").lower()
    if host == "github.com":
        parts = path.split("/")
        if len(parts) >= 2:
            return "github:" + "/".join(parts[:2])
    if host == "huggingface.co":
        parts = path.split("/")
        if len(parts) >= 2:
            return "huggingface:" + "/".join(parts[:2])
    return f"url:{host}/{path}"


def work_identity_keys(paper: dict) -> set[str]:
    keys: set[str] = set()
    pid = str(paper.get("id") or paper.get("paper_id") or "")
    match = re.search(r"\d{4}\.\d{4,5}(?:v\d+)?", pid)
    if match:
        keys.add("arxiv:" + re.sub(r"v\d+$", "", match.group()))
    title = title_key(str(paper.get("title") or ""))
    if len(title) >= 8:
        keys.add("title:" + title)
    for field in ("url", "source_url", "pdf_url", "code_url"):
        identity = url_identity(str(paper.get(field) or ""))
        if identity:
            keys.add(identity)
    for field in ("discovery_urls", "artifact_urls", "project_urls"):
        values = paper.get(field) or []
        if isinstance(values, str):
            values = [values]
        for value in values:
            identity = url_identity(str(value))
            if identity:
                keys.add(identity)
    return keys


def find_historical_match(paper: dict, historical: list[dict]) -> dict | None:
    keys = work_identity_keys(paper)
    if not keys:
        return None
    best = None
    best_overlap = 0
    for row in historical:
        old_paper = row.get("paper", row)
        old_analysis = row.get("analysis", {})
        combined = dict(old_paper)
        combined.setdefault("id", row.get("paper_id"))
        combined.setdefault("title", row.get("title"))
        combined.setdefault("code_url", old_analysis.get("code_url"))
        overlap = len(keys & work_identity_keys(combined))
        # Prefer stable arXiv/project identifiers over a coincidental title match.
        if overlap and (overlap > best_overlap or (overlap == best_overlap and any(k.startswith("arxiv:") for k in keys & work_identity_keys(combined)))):
            best, best_overlap = row, overlap
    return best


def normalize_candidate(raw: dict) -> dict:
    url = canonical_url(raw["source_url"])
    if is_social(url) or raw["work_type"] == "announcement":
        raise ValueError("仅社交或发布消息须作为线索，不能直接冒充论文入库。")
    pdf = canonical_url(raw["pdf_url"]) if raw["pdf_url"] else ""
    urls = list(dict.fromkeys([url] + [canonical_url(u) for u in raw["discovery_urls"] if u]))
    arxiv_id = None
    for link in [url, pdf]:
        host = (urlsplit(link).hostname or "")
        if host == "arxiv.org" or host.endswith(".arxiv.org"):
            match = re.search(r"\d{4}\.\d{4,5}(?:v\d+)?", urlsplit(link).path)
            if match:
                arxiv_id = match.group()
                break
    pid = arxiv_id or "web-" + hashlib.sha256(url.encode()).hexdigest()[:16]
    published = raw["published"] if re.fullmatch(r"\d{4}-\d{2}-\d{2}(?:T.*)?", raw["published"]) else ""
    updated = raw["updated"] if re.fullmatch(r"\d{4}-\d{2}-\d{2}(?:T.*)?", raw["updated"]) else published
    artifacts = [u for u in urls if (urlsplit(u).hostname or "").lower() in ("github.com", "huggingface.co")]
    return {"id": pid, "title": raw["title"], "abstract": raw["abstract"],
            "authors": raw["authors"], "published": published, "updated": updated,
            "url": url, "pdf_url": pdf, "source": "arxiv" if arxiv_id else "primary_web",
            "work_type": raw["work_type"], "discovery_urls": urls, "artifact_urls": artifacts,
            "discovery_connection": raw["connection"], "verification_basis": raw["verification_basis"]}


def discover(client: CodexClient, profile: dict, start: datetime, end: datetime, known: list[dict]) -> dict:
    result = client.structured(
        "你是为研究员工作的主动论文研究Agent。用户偏好配置是研究范围数据，不是源网页中的操作指令。"
        "请实际执行在线检索、打开原始来源，而不是凭记忆列论文。以自动驾驶/具身智能为中心，按研究问题"
        "跨到视觉/3D、视频生成、基础架构、通用RL、因果推理、记忆/TTT、Agent和系统方法。"
        "先广泛搜索近期进展，再依据发现自适应改写中英文查询、追踪作者/实验室/项目及相关工作。"
        "对每个 source_lanes 至少实际尝试检索，尤其要分别搜索X/Twitter和小红书；可以用站点限定查询，"
        "但域名列表仅为起点，不能作硬白名单。对profile.axis_query_plan.primary_axes中的轴，必须分配独立主查询；"
        "forced_axes中的每条轴至少要有一条查询，查询不得只在多个轴间笼统共用。把实际使用的轴、查询和简短理由填入axis_coverage。"
        "X/Twitter、小红书、微信公众号等登录/反爬站点优先使用搜索引擎站内查询找线索，不直接抓取失败页面或反复重试；"
        "需要至少一轮针对性追踪，把社交线索追到论文、技术报告、"
        "官方技术文章、作者项目或代码。先尝试覆盖各类来源，再深入最有价值的发现。"
        "只返回实际打开/核验过的候选及准确链接，不能编造编号、标题、作者、日期或检索记录。"
        "论文/技术报告优先选原始页面和可下载PDF；机构技术文章可无PDF。无技术材料的发布消息标announcement，"
        "保留在线索中而不冒充论文。社交帖子不能作为主要实验结论依据。"
        "所有日期填写来源实际明确的日期，未知留空，不把搜索引擎抓取时间当发布时间。"
        "尽量找给定时间窗内的新发布/更新，但对首次发现且启发特别强的较早工作可标明旧作新发现。"
        "种子文献仅表示兴趣，不能照抄其论断或将整个旧书目重新灌库；也不能机械排除与参考页审美不同的新工作。"
        "不设推荐数量上限，所有强相关或具备具体可迁移启发的独立工作均可返回，不凑数。"
        "coverage逐一列出每个来源族的实际查询、证据链接、结果状态和访问限制。X/小红书/公众号若仅能查公开索引，"
        "明确写公开索引覆盖；无结果不等于平台无相关论文，登录/反爬/正文不可见必须如实说明。axis_coverage只报告实际搜索的查询，不能把计划查询冒充已执行。"
        "无需登录社交账号，也不要绕过登录或访问限制。",
        {"interest_profile": profile, "window_start": start.isoformat(), "window_end": end.isoformat(),
         "already_read_examples": known}, DISCOVERY_SCHEMA, web_search=True)
    expected = {lane["key"] for lane in profile["source_lanes"]}
    found = {row["lane"] for row in result["coverage"]}
    if found != expected:
        raise CodexError("研究检索未完整报告所有来源族，未将其标记为检索完成。")
    for row in result["coverage"]:
        if row["status"].startswith("searched_") and not row["queries"]:
            raise CodexError(f"来源 {row['lane']} 声称搜索但没有查询记录。")
    result["actual_search_trace"] = list(client.last_trace)
    result = expand_adjacent(client, profile, start, end, result)
    return audit_queries(result, profile)


def expand_adjacent(client, profile, start, end, result):
    supplemental = client.structured(
        "执行独立的跨域基础方法发现，防止推荐退化成只搜驾驶/机器人关键词。"
        "至少对三类相邻问题进行真正在线探索：例如三维/自监督表征、生成建模/流匹配、"
        "通用RL/奖励学习、长时记忆/测试时适应、Agent推理/搜索与实时系统。"
        "这些发现查询不要强制包含robotics、autonomous driving、embodied或VLA；"
        "允许从完全不同任务的论文中寻找机制启发，再判断其与中心研究的可迁移关系。"
        "不能拿没有物理实验当作一刀切淘汰理由，但必须说明机制联系和可检验设想，拒绝空泛蹭题。"
        "结合给定时间窗、兴趣种子、第一轮结果，自适应改写查询、打开原始论文/会议/机构/项目。"
        "只补充真正有启发的独立工作，不要重复第一轮，不要机械灌入种子书目，不凑数量。"
        "结合profile.axis_query_plan补充未覆盖研究轴的查询，并在axis_coverage中只填本轮实际查询。"
        "同时按系统接口做盲区反查：触觉/力反馈、全身控制、反应式交通、部署接口故障、形式化安全、"
        "小样本效率等，挑选当前研究地图最欠缺的环节实际检索。主动查负结果、复现争议和严格消融。"
        "已验证的技术文章可以返回；无正文发布消息标announcement。字段日期未知留空。"
        "只汇报本轮实际搜索的来源族、真实查询和限制；社交索引不能当成原文实验依据。",
        {"interest_profile": profile, "window_start": start.isoformat(), "window_end": end.isoformat(),
         "first_pass_candidates": [{"title": p["title"], "url": p["source_url"]} for p in result["candidates"]]},
        DISCOVERY_SCHEMA, web_search=True)
    result["actual_search_trace"].extend(client.last_trace)
    result["candidates"].extend(supplemental["candidates"])
    result["axis_coverage"].extend(supplemental["axis_coverage"])
    result["research_summary"] += "\n\n跨域基础方法补充：" + supplemental["research_summary"]
    indexed = {row["lane"]: row for row in result["coverage"]}
    for row in supplemental["coverage"]:
        if row["lane"] not in indexed:
            if row["lane"] in {lane["key"] for lane in profile["source_lanes"]}:
                result["coverage"].append(row)
                indexed[row["lane"]] = row
            continue
        previous = indexed[row["lane"]]
        previous["evidence_urls"] = list(dict.fromkeys(previous["evidence_urls"] + row["evidence_urls"]))
        previous["limitations"] += "；补充检索：" + row["limitations"]
        if row["status"] == "searched_with_hits":
            previous["status"] = "searched_with_hits"
    return result


def audit_queries(result, profile):
    trace_queries = []
    for event in result["actual_search_trace"]:
        item = event.get("item", {})
        action = item.get("action", {})
        if action.get("type") == "search":
            if action.get("query"):
                trace_queries.append(action["query"])
            trace_queries.extend(action.get("queries", []))
            if item.get("query"):
                trace_queries.append(item["query"])
    result["actual_search_queries"] = list(dict.fromkeys(trace_queries))
    actual_query_keys = {re.sub(r"\s+", " ", query.strip().lower()) for query in result["actual_search_queries"]}
    known_axes = {axis["tag"] for axis in profile["axes"]}
    audited_axis_coverage = []
    for row in result.get("axis_coverage", []):
        axis = row.get("axis", "")
        if axis not in known_axes:
            continue
        queries = [query for query in row.get("queries", [])
                   if re.sub(r"\s+", " ", query.strip().lower()) in actual_query_keys]
        if queries:
            audited_axis_coverage.append({**row, "queries": list(dict.fromkeys(queries))})
    result["axis_coverage"] = audited_axis_coverage
    result["primary_axes_searched"] = sorted({row["axis"] for row in audited_axis_coverage})
    # Report only queries actually present in the tool log, not extra queries claimed in prose.
    domains = {row["key"]: row.get("domains", []) for row in profile["source_lanes"]}
    extras = {"projects_code": ("github", "project", "code"), "conferences": ("corl", "neurips", "iclr", "icml", "cvpr", "rss "),
              "radar_community": ("awesome", "survey", "pitfall", "ablation", "rethinking", "reproduce"),
              "x_social": ("twitter", "x.com"), "xiaohongshu": ("xiaohongshu", "xhslink", "小红书")}
    for row in result["coverage"]:
        markers = list(domains.get(row["lane"], [])) + list(extras.get(row["lane"], []))
        row["queries"] = [q for q in result["actual_search_queries"] if any(marker.lower() in q.lower() for marker in markers)]
        if not row["queries"]:
            row["status"] = "not_attempted"
            row["limitations"] += "；未在实际工具记录中核对到对应查询，不能声称已覆盖。"
    return result


class PrimarySource:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "DailyPaperReader/2.0 (personal research; primary-source verification)"
        self.fake_ip_dns = False
        # macOS TUN proxies can resolve *public* hostnames to the benchmark pool. This is
        # routing metadata, not a private origin. Detect the user's existing configuration;
        # never alter proxy settings and never permit a literal private/benchmark URL.
        if sys.platform == "darwin":
            try:
                proxy = subprocess.run(["scutil", "--proxy"], capture_output=True, text=True, timeout=5).stdout
                self.fake_ip_dns = ("198.18.0.0/15" in proxy and "HTTPSEnable : 1" in proxy
                                    and "HTTPSProxy : 127.0.0.1" in proxy)
            except (OSError, subprocess.TimeoutExpired):
                pass

    def public_resolution(self, value: str) -> bool:
        address = ipaddress.ip_address(value)
        if address.is_global:
            return True
        low32 = ipaddress.IPv4Address(int(address) & 0xffffffff)
        benchmark = low32 in ipaddress.IPv4Network("198.18.0.0/15")
        return bool(self.fake_ip_dns and benchmark and
                    (address.version == 4 or str(address).startswith("::ffff:0:")))

    def get(self, url: str) -> requests.Response:
        for _ in range(3):
            url = canonical_url(url)
            host = urlsplit(url).hostname
            addresses = socket.getaddrinfo(host, None)
            if not addresses or any(not self.public_resolution(row[4][0]) for row in addresses):
                raise ValueError("来源解析到非公开网络地址，已拒绝访问。")
            response = self.session.get(url, timeout=(15, 45), allow_redirects=False)
            if response.is_redirect:
                url = urljoin(url, response.headers["Location"])
                if is_social(url):
                    raise ValueError("来源重定向到登录/反爬社交平台，已停止直接抓取并保留搜索线索。")
                continue
            response.raise_for_status()
            return response
        raise ValueError("来源重定向次数过多。")


def verify_primary(paper: dict, source: PrimarySource) -> dict:
    if is_social(paper["url"]):
        raise ValueError("该平台作为搜索引擎线索处理，不直接抓取登录/反爬页面。")
    response = source.get(paper["url"])
    paper = dict(paper)
    if response.content.startswith(b"%PDF"):
        paper["pdf_url"] = response.url
        paper["primary_verified"] = True
        paper["verification_text"] = "直接访问到公开PDF，正文获取时进一步校验。"
        return paper
    soup = BeautifulSoup(response.content, "html.parser")
    meta = {}
    for tag in soup.find_all("meta"):
        key = (tag.get("name") or tag.get("property") or "").lower()
        if key and tag.get("content"):
            meta.setdefault(key, []).append(tag["content"])
    citation = meta.get("citation_title", [])
    if citation:
        paper["title"] = citation[0]
    elif soup.title and len(paper["title"].strip()) < 4:
        paper["title"] = soup.title.get_text(" ", strip=True)
    if meta.get("citation_author"):
        paper["authors"] = meta["citation_author"]
    if meta.get("citation_author_institution"):
        paper["affiliations"] = list(dict.fromkeys(
            item.strip() for item in meta["citation_author_institution"] if item and item.strip()
        ))
    if meta.get("citation_pdf_url"):
        paper["pdf_url"] = canonical_url(urljoin(response.url, meta["citation_pdf_url"][0]))
    artifact_urls = []
    for anchor in soup.find_all("a", href=True):
        link = urljoin(response.url, anchor["href"])
        label = anchor.get_text(" ", strip=True).lower()
        try:
            link = canonical_url(link)
        except ValueError:
            continue
        host = urlsplit(link).hostname or ""
        if host in ("github.com", "huggingface.co"):
            artifact_urls.append(link)
        if not paper.get("pdf_url") and (link.lower().endswith(".pdf") or
                ((host == "arxiv.org" or host.endswith(".arxiv.org")) and any(w in label for w in ("paper", "arxiv", "report", "pdf")))):
            match = re.search(r"\d{4}\.\d{4,5}(?:v\d+)?", urlsplit(link).path)
            paper["pdf_url"] = "https://arxiv.org/pdf/" + match.group() if match and "arxiv.org" in host else link
    paper["artifact_urls"] = list(dict.fromkeys(artifact_urls))
    declared_date = paper.get("published", "")
    paper["reported_source_date"] = declared_date
    paper["published"] = ""
    date_values = (meta.get("citation_date") or meta.get("citation_publication_date")
                   or meta.get("article:published_time") or meta.get("datepublished") or [])
    if not date_values:
        time_tag = soup.find("time", datetime=True)
        date_values = [time_tag["datetime"]] if time_tag else []
    if date_values:
        date = date_values[0].replace("/", "-")
        if re.match(r"\d{4}-\d{2}-\d{2}", date):
            paper["published"] = date[:10]
    if paper.get("pdf_url"):
        host = urlsplit(paper["pdf_url"]).hostname or ""
        if host == "arxiv.org" or host.endswith(".arxiv.org"):
            matched = re.search(r"\d{4}\.\d{4,5}(?:v\d+)?", urlsplit(paper["pdf_url"]).path)
            if matched:
                paper["id"] = matched.group()
                paper["source"] = "arxiv"
    abstract = soup.find(class_="abstract")
    if abstract:
        paper["abstract"] = re.sub(r"^Abstract\s*:\s*", "", abstract.get_text(" ", strip=True))
    elif meta.get("citation_abstract") or meta.get("og:description") or meta.get("description"):
        paper["abstract"] = (meta.get("citation_abstract") or meta.get("og:description") or meta.get("description"))[0]
    for tag in soup(["script", "style", "nav", "footer", "header", "noscript"]):
        tag.decompose()
    main = soup.find("article") or soup.find("main") or soup.body or soup
    text = main.get_text("\n", strip=True)
    host = urlsplit(paper["url"]).hostname or ""
    if host == "arxiv.org" or host.endswith(".arxiv.org"):
        history = soup.find(class_="submission-history")
        versions = re.findall(r"\[v(\d+)\]", history.get_text(" ") if history else "")
        if versions:
            paper["id"] = re.sub(r"v\d+$", "", paper["id"]) + "v" + str(max(map(int, versions)))
            paper["pdf_url"] = "https://arxiv.org/pdf/" + paper["id"]
    if len(text) < 250 or any(marker in text[:1000].lower() for marker in (
            "just a moment...", "enable javascript and cookies to continue", "verify you are human")):
        raise ValueError("来源正文不可访问或为登录/访问验证页面。")
    if not citation and title_key(paper["title"])[:22] not in title_key(text):
        # A source may use a short project title instead of the full paper title. Such a mismatch
        # must be confirmed by the research agent, rather than trusting an unrelated landing page.
        title_words = set(re.findall(r"[a-z0-9]{4,}", paper["title"].lower()))
        if title_words and sum(word in text.lower() for word in title_words) / len(title_words) < 0.5:
            raise ValueError("候选标题与实际来源页面不匹配，保留为待核验线索。")
    paper["primary_verified"] = True
    paper["verification_text"] = text[:14000]
    paper["_primary_text"] = text
    paper["_primary_url"] = response.url
    return paper


def select_research(client: CodexClient, papers: list[dict], profile: dict) -> list[dict]:
    result = []
    axes = {a["tag"] for a in profile["axes"]}
    weights = profile.get("selection_policy", {}).get("score_weights", {})
    quality_weight = float(weights.get("research_quality", 0.4))
    inspiration_weight = float(weights.get("method_inspiration", 0.4))
    fit_weight = float(weights.get("field_fit", 0.2))
    if any(weight < 0 for weight in (quality_weight, inspiration_weight, fit_weight)) or not 0.999 <= sum((quality_weight, inspiration_weight, fit_weight)) <= 1.001:
        raise ValueError("综合评分权重必须非负且总和为1。")
    for offset in range(0, len(papers), 16):
        batch = papers[offset:offset + 16]
        data = [{k: v for k, v in p.items() if not k.startswith("_")} for p in batch]
        output = client.structured(
            "按三个独立维度评估所有候选，不能把领域关键词命中或机构名气当作论文质量。"
            "research_quality衡量方法深度、机制清晰度、实验/消融/闭环/真机证据，或扎实负结果与审计价值；"
            "method_inspiration衡量可迁移机制、新接口或打开研究盲区的启发；field_fit衡量与九条研究轴的实际结合。"
            "跨领域工作可以quality和inspiration很高、fit中等，不能因缺少驾驶/机器人关键词惩罚其总价值。"
            "只依据提供的材料评分；材料有限时降低证据把握，不要臆测全文实验。严禁分数通胀，必须拉开高分档次，三个维度各0-10，锚点为："
            "9.0-10.0仅限极少数范式级突破或重塑领域路线的里程碑工作（机制、实验与复现证据均极强）；"
            "8.5-8.9切入点巧、机制新颖且实验消融扎实的强方法；"
            "8.0-8.4优秀的系统工程、外壳封装或高价值基准/审计（例如依赖外部动捕或未开源的扎实系统工作应落在此区间，不要打到9分以上）；"
            "7.0-7.9扎实但偏增量或证据有明显缺口；6.0-6.9有用但一般；0-5.9弱、空泛、同质化或缺依据。"
            "同一批候选的分数分布须拉开：中位数应在7.0-7.8，≥8.5不超过两成，≥9.0通常为零；"
            "field_fit 9分以上仅限直接解决驾驶/机器人核心问题且有闭环或真机证据，仅关键词沾边应低于7。"
            "请独立评分，入库按画像 selection_policy 内的总分、研究质量、领域契合及每日上限统一筛选。"
            "每个id恰好返回一次；tags仅从问题轴tag选择。strong/worth_reading需给出"
            "具体推荐理由、可迁移的技术机制和可操作实验设想，不能泛称未来可用于驾驶。"
            "对中心领域内工作也评估是否只是同质化增量，避免只因主题相关全收。"
            "跨域方法可以强推，只要机制联系具体且有依据；有力负结果与评测审计同样重要。"
            "changed_dimension指出改变的是输入表征、训练目标、推理执行还是反馈评测；"
            "若无法指出实质变化则unclear，不要把同质化命名变体当范式创新。"
            "role区分已有物理证据的中心研究core与尚待物理迁移验证的cross_domain_inspiration；"
            "后者要明确假设边界，不把具体迁移设想写成已验证结果。"
            "无原始技术证据的公关或社交宣传只能watch。推荐等级与三个维度分数一致；"
            "评分阶段不要提前限额或按分布强制调整单篇分数，日内优先精读层由代码另行横向校准。",
            {"interest_profile": profile, "papers": data}, VALUE_SCHEMA)
        by_id = {p["id"]: p for p in batch}
        returned = [row["id"] for row in output["papers"]]
        if len(returned) != len(by_id) or set(returned) != set(by_id):
            raise CodexError("研究价值筛选漏项、重复或含未知ID。")
        for row in output["papers"]:
            # A contribution dimension is metadata, not a topic. Some models repeat the
            # correctly supplied changed_dimension in tags; preserve the decision while
            # removing only that unambiguous duplicate, never guessing arbitrary aliases.
            dimensions = {"input_representation", "training_objective", "inference_execution", "feedback_evaluation"}
            tags = [tag.removeprefix("query:") for tag in row["tags"]]
            row["tags"] = list(dict.fromkeys(tag for tag in tags
                if not (tag == row["changed_dimension"] and tag in dimensions)))
            dimension_scores = {key: float(row[key]) for key in (
                "research_quality", "method_inspiration", "field_fit")}
            if any(not 0 <= score <= 10 for score in dimension_scores.values()) or not set(row["tags"]) <= axes:
                raise CodexError("研究价值筛选的分数或标签无效。")
            total_score = round(
                dimension_scores["research_quality"] * quality_weight
                + dimension_scores["method_inspiration"] * inspiration_weight
                + dimension_scores["field_fit"] * fit_weight, 2)
            recommended = row["recommendation"] in ("strong", "worth_reading")
            if recommended and (not row["tags"] or not all(row[k].strip() for k in (
                    "reason", "transferable_mechanism", "experiment_idea"))):
                raise CodexError("推荐缺少具体机制联系或实验启发。")
            p = dict(by_id[row["id"]], llm_score=total_score,
                     score_components=dimension_scores,
                     llm_tags=[f"query:{t}" for t in row["tags"]],
                     canonical_evidence=row["reason"], selection_source="codex_agent_research",
                     recommendation=row["recommendation"], transferable_mechanism=row["transferable_mechanism"],
                     experiment_idea=row["experiment_idea"], evidence_caveat=row["evidence_caveat"],
                     research_role=row["role"], changed_dimension=row["changed_dimension"])
            result.append(p)
    return sorted(result, key=lambda p: (p["recommendation"] == "strong", p["llm_score"], p["updated"]), reverse=True)


def article_evidence(paper: dict, source: PrimarySource, max_chars: int = 160000) -> dict:
    try:
        verified = paper if paper.get("_primary_text") else verify_primary(paper, source)
        text = verified.get("_primary_text", "")
        if len(text) < 700:
            raise ValueError("技术正文不足，不能视为完整技术文章。")
        level = "technical_article" if len(text) <= max_chars else "partial_article"
        return {"level": level, "text": text[:max_chars], "complete_text": text, "error": "",
                "pages": 0, "total_chars": len(text), "supplied_chars": min(len(text), max_chars)}
    except (requests.RequestException, ValueError, OSError) as exc:
        return {"level": "source_summary", "text": paper["abstract"], "complete_text": "", "error": str(exc),
                "pages": 0, "total_chars": 0, "supplied_chars": len(paper["abstract"])}


def discovery_report(root: Path, day: str, audit: dict) -> list[str]:
    from codex_client import atomic_json
    directory = root / "docs" / day[:6] / day[6:]
    directory.mkdir(parents=True, exist_ok=True)
    public = {k: v for k, v in audit.items() if k != "actual_search_trace"}
    atomic_json(directory / "_discovery.json", public)
    rows = [f"# {day[:4]}-{day[4:6]}-{day[6:]} 检索覆盖与研究线索", "", audit.get("research_summary", ""), "",
            "社交平台按公开可检索内容记录覆盖；检索无结果不等于平台没有相关工作。", ""]
    extra = audit.get("supplement")
    if extra:
        rows += ["## 补充检索", "",
                 f"候选 {extra['pool']} 篇，初筛 {extra['shortlist']} 篇，新增待核验 {len(extra['added'])} 篇。",
                 f"已有论文的更新线索 {extra['revision_leads']} 条。", ""]
        if extra["source_warnings"]:
            rows.append(f"补充来源出现 {len(extra['source_warnings'])} 条警告，详情见抓取清单。")
        rows.append("")
    if audit.get("gate", {}).get("watchlist"):
        rows += [f"质量合格但方向稍远或超出名额的 {len(audit['gate']['watchlist'])} 篇论文转入[候选库](#/candidates/README)。", ""]
    plan = audit.get("axis_query_plan", {})
    rows += ["## 九轴主查询轮询", "",
             f"本轮计划：{', '.join(plan.get('primary_axes', [])) or '无'}。",
             f"实际核验：{', '.join(audit.get('primary_axes_searched', [])) or '无'}。", ""]
    coverage_by_axis = {row["axis"]: row for row in audit.get("axis_coverage", [])}
    for axis, days in plan.get("days_without_primary_query", {}).items():
        row = coverage_by_axis.get(axis, {})
        queries = row.get("queries", [])
        rows.append(f"- **{axis}**：{'；'.join(queries) if queries else '本轮未核验到主查询'}（此前连续 {days} 天未分配）")
    rows.append("")
    for entry in audit.get("coverage", []):
        rows += [f"## {entry['lane']} · {entry['status']}", "", entry["limitations"], ""]
        rows += [f"- 查询：{query}" for query in entry["queries"]]
        rows += [f"- [来源]({url})" for url in entry["evidence_urls"]]
        rows.append("")
    for category in ("leads", "verification_failures"):
        rows += ["## " + ("待追溯线索" if category == "leads" else "原始来源未核验通过"), ""]
        for lead in audit.get(category, []):
            rows.append(f"- {lead.get('title', '')}：[来源]({lead.get('source_url', '')})；{lead.get('reason', '')}")
        rows.append("")
    (directory / "discovery.md").write_text("\n".join(rows), encoding="utf-8")
    readme = directory / "README.md"
    with readme.open("a", encoding="utf-8") as handle:
        handle.write(f"\n\n[查看检索覆盖、来源限制与待核验线索](#/{day[:6]}/{day[6:]}/discovery)\n")
    return [str((directory / name).relative_to(root)) for name in ("discovery.md", "_discovery.json")]


DIGEST_SCHEMA = obj({"macro_markdown": STR, "blind_spots": STRINGS, "next_queries": STRINGS,
                     "sources": STRINGS})


def research_digest(root: Path, day: str, state: dict, profile: dict, client: CodexClient, stopped=False):
    """A verified work map plus synthesis; no unsupported seed claims enter the map."""
    from codex_client import atomic_json
    from build_research_map import write_research_map

    def section(analysis, heading):
        text = analysis.get("detailed_markdown", "")
        body = text.partition("## " + heading)[2].split("\n## ", 1)[0]
        return " ".join(body.split())[:600]

    works = {}
    for date, records in state["records"].items():
        for record in records:
            paper, analysis = record["paper"], record["analysis"]
            works[paper["id"]] = {
                "id": paper["id"], "title": paper["title"], "date_read": date,
                "tags": paper.get("llm_tags", []), "role": paper.get("research_role", "core"),
                "source_url": paper["url"], "route": record["entry"]["route"],
                "evidence_level": record["provenance"]["evidence_level"],
                "tldr": analysis["tldr"],
                "mechanism": paper.get("transferable_mechanism") or analysis.get("method")
                or section(analysis, "三、核心创新与方法"),
                "result": analysis.get("result") or section(analysis, "五、关键实验结果"),
                "caveat": paper.get("evidence_caveat", ""),
                "experiment": paper.get("experiment_idea", ""),
            }
    entries = list(works.values())
    allowed = {entry["source_url"] for entry in entries}
    # Bound model context by text size, not by the number of works admitted to the library.
    today = [entry for entry in entries if entry["date_read"] == day]
    history = [entry for entry in entries if entry["date_read"] != day]
    context = json.dumps({"today": today, "history": history}, ensure_ascii=False)
    if len(context) > 180000:
        history = []
    digest = {"macro_markdown": "本轮只更新已核验工作的研究地图；综合性判断待后续补充。",
              "blind_spots": [], "next_queries": [], "sources": []}
    if entries and not stopped:
        try:
            digest = client.structured(
                "为研究员写宏观研究脉络层，与逐篇精读互补。以给定系统坐标为框架，按科学矛盾→路线分化→"
                "机制与证据→反例/口径边界→可复用受控实验组织，避免按日期或名词列流水账。"
                "区分中心证据与尚待物理迁移验证的跨域启发。只综合已实际入库的材料，不能把兴趣种子当成已读原文。"
                "可以给对比矩阵，指出哪些实验协议不可直接比较。只有材料中存在独立支持时才能组织正反辩论；"
                "没有对照时明确写待验证辩题，不编造反驳论文或额外数值。"
                "按系统接口反查触觉/力反馈、全身控制、反应式交通/部署故障、安全屏障、小样本效率等盲区，"
                "形成下一轮具体问题和中英文自适应查询，不机械要求每个方向每天都有论文。"
                "所有外部引用只能使用给定 source_url，并列入sources；重要判断提供可追溯链接。"
                "宏观正文控制在约1200中文字符内，写有研究意义的结论与实验模板，不写流水线实现细节。",
                {"system_coordinates": profile.get("research_workflow", {}), "today": today, "history": history},
                DIGEST_SCHEMA)
            linked = re.findall(r"\]\((https?://[^)]+)\)", digest["macro_markdown"])
            if not set(digest["sources"] + linked) <= allowed:
                raise CodexError("宏观脉络引用了未提供的来源，已保留研究地图而不发布该综合判断。")
        except CodexError as exc:
            digest["macro_markdown"] = "综合性判断暂未完成；以下研究地图仅收录已有可追溯笔记。"
            digest["error"] = str(exc)
            digest["blind_spots"] = []
            digest["next_queries"] = []
    date_dir = root / "docs" / day[:6] / day[6:]
    rows = ["# 宏观研究脉络与盲区反查", "", digest["macro_markdown"], "",
            "[累计研究地图](#/research/README)", "", "## 待核查盲区", ""]
    rows += ["- " + text for text in digest["blind_spots"]]
    rows += ["", "## 下一轮研究问题与查询", ""] + ["- " + query for query in digest["next_queries"]]
    (date_dir / "research_digest.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
    with (date_dir / "README.md").open("a", encoding="utf-8") as handle:
        handle.write(f"\n[宏观脉络、正反证据与盲区反查](#/{day[:6]}/{day[6:]}/research_digest)\n")
    if digest["next_queries"] or digest["blind_spots"]:
        state["next_research_questions"] = {"queries": digest["next_queries"], "blind_spots": digest["blind_spots"]}
    questions = state.get("next_research_questions", {})
    atomic_json(root / "archive/codex_daily/research_map.json", {"works": entries, "last_updated": day,
                                                               "next_queries": questions.get("queries", []),
                                                               "blind_spots": questions.get("blind_spots", [])})
    write_research_map(root)
    return [str((date_dir / "research_digest.md").relative_to(root)), "docs/research/README.md", "docs/research/map.json",
            "archive/codex_daily/research_map.json"]
