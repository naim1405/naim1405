"""Builds the terminal-style project cards in this folder.

    python3 assets/make_cards.py

Edit CARDS below and re-run; the README links each card image to its repo.
"""

from pathlib import Path
from xml.sax.saxutils import escape

CARDS = {
    "market-mind": (
        "AI sales agent for Facebook shops",
        [
            "Messenger replies in English, Bangla, Banglish",
            "8 DB-backed tools: search, photos, bargain,",
            "  quote, order, track",
            "floor price never reaches the model",
            "hybrid RAG: pgvector + full-text + RRF",
            "MCP server: 10 tools, 3 resources, 2 prompts",
        ],
        "python  fastapi  pgvector  langchain  mcp",
    ),
    "neoRMS": (
        "Multi-tenant restaurant platform backend",
        [
            "13 modules over a 23-entity Prisma schema",
            "tenant check per request + at WS handshake",
            "3 role-scoped Socket.IO namespaces",
            "SSLCommerz checkout, server-verified IPN",
            "",
            "@ Brain Station 23 industrial attachment",
        ],
        "typescript  express  prisma  postgres",
    ),
    "visionguard": (
        "Real-time shoplifting detection",
        [
            "WebRTC camera feeds -> live dashboard",
            "detection moved client-side: less GPU",
            "YOLO + STG-NF pose-anomaly model",
            "Telegram alerts, heartbeat reconnect",
            "",
            "SOLVIO AI Hackathon 2025: 1st Runner-Up",
        ],
        "python  pytorch  aiortc  nextjs",
    ),
    "nullOS": (
        "32-bit x86 kernel from scratch",
        [
            "bootloader -> protected mode",
            "higher-half kernel, GDT, IDT",
            "PIC remapping, IRQ-driven drivers",
            "paging; memory manager next",
            "",
            "because backends sit on something",
        ],
        "c  x86-asm  qemu  make",
    ),
}

W, LINE = 400, 19
FONT = 'ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace'


def card(name: str, summary: str, points: list[str], stack: str) -> str:
    rows = [
        f'<text y="62"><tspan class="u">naim</tspan>:<tspan class="p">~/{escape(name)}</tspan>$ cat README</text>',
        f'<text y="86" class="h">{escape(summary)}</text>',
    ]
    y = 86
    for point in points:
        y += LINE
        if not point:
            continue
        # indented continuation lines get no bullet
        text = escape(point) if point.startswith("  ") else f'<tspan class="b">›</tspan> {escape(point)}'
        rows.append(f'<text y="{y}">{text}</text>')
    y += LINE + 8
    rows.append(f'<text y="{y}" class="s">{escape(stack)}</text>')
    h = y + 22
    body = "\n    ".join(rows)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{escape(name)}: {escape(summary)}">
  <style>
    text {{ font-family: {FONT}; font-size: 12.5px; fill: #c9d1d9; white-space: pre; }}
    .u {{ fill: #3fb950; font-weight: 700; }} .p {{ fill: #58a6ff; font-weight: 700; }}
    .h {{ fill: #f0f6fc; font-weight: 700; }} .b {{ fill: #3fb950; }}
    .s {{ fill: #d2a8ff; }} .t {{ fill: #8b949e; font-size: 11px; }}
  </style>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="8" fill="#0d1117" stroke="#30363d"/>
  <path d="M0.5 30 H{W - 0.5}" stroke="#30363d"/>
  <circle cx="18" cy="15" r="5" fill="#ff5f57"/><circle cx="34" cy="15" r="5" fill="#febc2e"/><circle cx="50" cy="15" r="5" fill="#28c840"/>
  <text x="{W // 2}" y="19" text-anchor="middle" class="t">~/{escape(name)}</text>
  <g transform="translate(16 0)">
    {body}
  </g>
</svg>
"""


if __name__ == "__main__":
    out = Path(__file__).parent
    for name, (summary, points, stack) in CARDS.items():
        assert len(points) == 6, f"{name}: keep 6 lines so cards line up in the grid"
        (out / f"card-{name}.svg").write_text(card(name, summary, points, stack))
        print("wrote", f"card-{name}.svg")
