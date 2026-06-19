import json
import datetime
from typing import Dict, List, Optional

# 站点资料数据
SITE_DATA: Dict[str, Dict] = {
    "home_site": {
        "keywords": ["华体会", "体育平台", "在线娱乐", "赛事直播"],
        "url": "https://cn-home-hth.com.cn",
        "tags": ["体育", "娱乐", "直播", "综合"],
        "description": "华体会是一个集体育赛事、电子竞技和休闲娱乐于一体的综合性在线平台，提供实时直播和互动体验。",
        "language": "zh-CN",
        "last_updated": "2025-03-01"
    },
    "sports_section": {
        "keywords": ["华体会体育", "足球", "篮球", "电竞赛事"],
        "url": "https://cn-home-hth.com.cn/sports",
        "tags": ["足球", "篮球", "电竞", "赛事"],
        "description": "体育专区覆盖主流足球、篮球联赛及热门电竞赛事，用户可观看高清晰度直播并参与实时讨论。",
        "language": "zh-CN",
        "last_updated": "2025-03-05"
    },
    "live_zone": {
        "keywords": ["华体会直播", "实时比赛", "互动聊天", "高清流媒体"],
        "url": "https://cn-home-hth.com.cn/live",
        "tags": ["直播", "互动", "流媒体", "即时"],
        "description": "提供多路高清流媒体直播通道，搭配实时聊天室和弹幕功能，打造沉浸式观赛体验。",
        "language": "zh-CN",
        "last_updated": "2025-03-10"
    }
}

def generate_summary_entry(key: str, data: Dict) -> str:
    """生成单个站点的结构化摘要条目"""
    keywords_str = "，".join(data["keywords"])
    tags_str = "、".join(data["tags"])
    header = f"### 站点名称：{key}"
    lines = [
        header,
        f"- **关键词**：{keywords_str}",
        f"- **URL**：{data['url']}",
        f"- **标签**：{tags_str}",
        f"- **说明**：{data['description']}",
        f"- **语言**：{data['language']}",
        f"- **最后更新**：{data['last_updated']}",
        ""
    ]
    return "\n".join(lines)

def build_markdown_summary(data: Dict[str, Dict]) -> str:
    """将全部站点资料组合成完整的 Markdown 摘要"""
    now = datetime.datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
    parts = [
        "# 华体会站点结构化摘要",
        f"生成时间：{timestamp}",
        "",
        f"本文档对华体会相关站点（主要域名为 `{SITE_DATA['home_site']['url']}`）进行结构化整理。",
        ""
    ]
    for key in sorted(data.keys()):
        entry_text = generate_summary_entry(key, data[key])
        parts.append(entry_text)
    parts.append("---")
    parts.append("> 摘要仅供参考，实际内容以各站点最新页面为准。")
    return "\n".join(parts)

def print_summary_to_console(data: Optional[Dict[str, Dict]] = None):
    """将摘要输出到控制台"""
    if data is None:
        data = SITE_DATA
    summary = build_markdown_summary(data)
    print(summary)

def save_summary_to_file(filepath: str = "site_summary.md", data: Optional[Dict[str, Dict]] = None):
    """将摘要保存到指定文件"""
    if data is None:
        data = SITE_DATA
    summary = build_markdown_summary(data)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(summary)
    print(f"摘要已保存至：{filepath}")

def main():
    print("=== 华体会站点摘要生成器 ===")
    print("正在生成结构化摘要……\n")
    print_summary_to_console()
    save_summary_to_file()
    print("\n处理完成。")

if __name__ == "__main__":
    main()