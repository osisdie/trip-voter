#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path


import os

OUTPUT_PATH = Path(__file__).resolve().parent / "vote.html"

def load_env():
    """Simple .env loader to avoid external dependencies"""
    env_path = Path(__file__).resolve().parent / ".env"
    if not env_path.exists():
        return
    
    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                key, value = line.split("=", 1)
                os.environ[key] = value

load_env()

# Google Form configuration (Loaded from .env)
GOOGLE_FORM_ACTION_URL = os.environ.get("GOOGLE_FORM_ACTION_URL", "REPLACE_ME")
GOOGLE_FORM_RESULTS_URL = os.environ.get("GOOGLE_FORM_RESULTS_URL", "REPLACE_ME")
GOOGLE_FORM_FIELDS = {
    "name": os.environ.get("GOOGLE_ENTRY_NAME", "entry.REPLACE_ME"),
    "people": os.environ.get("GOOGLE_ENTRY_PEOPLE", "entry.REPLACE_ME"),
    "candidates": os.environ.get("GOOGLE_ENTRY_CANDIDATES", "entry.REPLACE_ME"),
    "availability": os.environ.get("GOOGLE_ENTRY_AVAILABILITY", "entry.REPLACE_ME"),
    "note": os.environ.get("GOOGLE_ENTRY_NOTE", "entry.REPLACE_ME"),
}

CANDIDATES = [
    {
        "id": "dongfang",
        "name": "南投水里｜東方海悅輕旅",
        "url": "https://twstay.tw/dongfang/",
        "location": "南投水里市區，近車埕、集集、日月潭",
        "rooms": "12 間套房（符合 6-7 間以上需求）",
        "prices": [
            "假日：18 人 24,000；20 人 26,000；32 人 38,000；40 人 45,000",
            "國定假日／連假：可能接近假日價上限，需向業者確認",
        ],
        "firefly": "距離蓮因寺／民和村賞螢點約 15-20 分鐘車程",
        "highlights": ["KTV", "電動麻將", "烤肉場地", "交誼廳寬敞"],
        "images": [
            {
                "url": "https://images.unsplash.com/photo-1505691938895-1758d7feb511?auto=format&fit=crop&w=800&q=80",
                "alt": "客房示意",
            },
            {
                "url": "https://images.unsplash.com/photo-1507089947368-19c1da9775ae?auto=format&fit=crop&w=800&q=80",
                "alt": "大廳空間示意",
            },
        ],
    },
    {
        "id": "bobo",
        "name": "台中谷關｜波波的家（BoBo House）",
        "url": "http://www.bobohouse.com.tw/roomcontent.html?rid=33131#menu",
        "location": "台中谷關山區，台中市區車程約 1.5 小時",
        "rooms": "房間數未提供（需向業者確認，目標 ≥ 7 間）",
        "prices": [
            "假日：18 人 19,500（平日 14,000 起）",
            "國定假日／連假：定價 28,000 或更高，需向業者確認",
        ],
        "firefly": "谷關深山林區生態佳，附近步道適合賞螢",
        "highlights": ["親子設施多", "溜滑梯", "塗鴉牆", "近溫泉區"],
        "images": [
            {
                "url": "https://images.unsplash.com/photo-1445019980597-93fa8acb246c?auto=format&fit=crop&w=800&q=80",
                "alt": "山林住宿示意",
            },
            {
                "url": "https://images.unsplash.com/photo-1502005097973-6a7082348e28?auto=format&fit=crop&w=800&q=80",
                "alt": "親子空間示意",
            },
        ],
    },
    {
        "id": "zhenmeilu",
        "name": "南投埔里｜臻美蘆 Villa",
        "url": "https://twstay.com/RWD2/rooms.aspx?BNB=zhenmeilu&ROOM_ID=MYC24006206",
        "location": "埔里市區附近，台中高鐵約 40 分鐘車程",
        "rooms": "16-20 人提供 6 間（略低於 7 間保險線）",
        "prices": [
            "假日：29,300（平日 22,800）",
            "連續假日／定價：35,800",
        ],
        "firefly": "埔里周邊山區可規劃賞螢點（需再確認）",
        "highlights": ["大草坪", "烤肉區", "KTV", "小酒吧"],
        "images": [
            {
                "url": "https://images.unsplash.com/photo-1506126613408-eca07ce68773?auto=format&fit=crop&w=800&q=80",
                "alt": "庭園草坪示意",
            },
            {
                "url": "https://images.unsplash.com/photo-1505691938895-1758d7feb511?auto=format&fit=crop&w=800&q=80",
                "alt": "房型示意",
            },
        ],
    },
]

AVAILABILITY_OPTIONS = [
    {"id": "apr11-12", "label": "4/11 - 4/12（2 天 1 夜）"},
    {"id": "apr18-19", "label": "4/18 - 4/19（2 天 1 夜）"},
    {"id": "apr25-26", "label": "4/25 - 4/26（2 天 1 夜）"},
    {"id": "may1-3", "label": "5/1 - 5/3（3 天 2 夜）"},
    {"id": "may1-2", "label": "5/1 - 5/2（2 天 1 夜）"},
    {"id": "may2-3", "label": "5/2 - 5/3（2 天 1 夜）"},
    {"id": "may9-10", "label": "5/9 - 5/10（2 天 1 夜）"},
    {"id": "may16-17", "label": "5/16 - 5/17（2 天 1 夜）"},
    {"id": "may23-24", "label": "5/23 - 5/24（2 天 1 夜）"},
    {"id": "may30-31", "label": "5/30 - 5/31（2 天 1 夜）"},
    {"id": "jun6-7", "label": "6/6 - 6/7（2 天 1 夜）"},
    {"id": "jun13-14", "label": "6/13 - 6/14（2 天 1 夜）"},
    {"id": "jun19-21", "label": "6/19 - 6/21（3 天 2 夜）"},
    {"id": "jun19-20", "label": "6/19 - 6/20（2 天 1 夜）"},
    {"id": "jun20-21", "label": "6/20 - 6/21（2 天 1 夜）"},
    {"id": "jun27-28", "label": "6/27 - 6/28（2 天 1 夜）"},
    {"id": "other", "label": "其他（備註說明）"},
]


def render_candidate_card(candidate: dict[str, object]) -> str:
    prices = "".join(f"<li>{line}</li>" for line in candidate["prices"])
    highlights = "".join(f"<span class=\"tag\">{item}</span>" for item in candidate["highlights"])
    images = "".join(
        f"<img src=\"{image['url']}\" alt=\"{image['alt']}\" loading=\"lazy\" />"
        for image in candidate["images"]
    )
    return f"""
      <article class="card">
        <div class="card__header">
          <h3>{candidate['name']}</h3>
          <a href="{candidate['url']}" target="_blank" rel="noreferrer">官網連結</a>
        </div>
        <div class="gallery">
          {images}
        </div>
        <p><strong>地點：</strong>{candidate['location']}</p>
        <p><strong>房間數：</strong>{candidate['rooms']}</p>
        <div>
          <strong>包棟價格（假日／連假估）：</strong>
          <ul>
            {prices}
          </ul>
        </div>
        <p><strong>螢火蟲：</strong>{candidate['firefly']}</p>
        <div class="tags">{highlights}</div>
        <label class="checkbox">
          <input type="checkbox" name="candidates" value="{candidate['id']}">
          我要投這間
        </label>
      </article>
    """


def build_html() -> str:
    cards = "\n".join(render_candidate_card(candidate) for candidate in CANDIDATES)
    availability_options = "\n".join(
        f"""
        <label class="checkbox">
          <input type="checkbox" name="availability" value="{option['id']}">
          {option['label']}
        </label>
        """
        for option in AVAILABILITY_OPTIONS
    )
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>THS 2026 年度同學會候選投票</title>
    <style>
      :root {{
        color-scheme: light;
        font-family: "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", sans-serif;
        background: #f6f7fb;
      }}
      body {{
        margin: 0;
        padding: 24px;
        color: #1d1f2b;
      }}
      header {{
        max-width: 960px;
        margin: 0 auto 24px auto;
      }}
      h1 {{
        margin-bottom: 8px;
      }}
      .subtitle {{
        color: #5f6481;
        margin-top: 0;
      }}
      .grid {{
        display: grid;
        gap: 16px;
        grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
        max-width: 960px;
        margin: 0 auto 24px auto;
      }}
      .card {{
        background: white;
        border-radius: 16px;
        padding: 16px;
        box-shadow: 0 10px 30px rgba(31, 39, 80, 0.08);
        display: flex;
        flex-direction: column;
        gap: 12px;
      }}
      .card__header {{
        display: flex;
        flex-direction: column;
        gap: 6px;
      }}
      .card__header a {{
        color: #304ffe;
        text-decoration: none;
        font-size: 14px;
      }}
      .tags {{
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
      }}
      .gallery {{
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
        gap: 8px;
      }}
      .gallery img {{
        width: 100%;
        height: 110px;
        object-fit: cover;
        border-radius: 12px;
      }}
      .tag {{
        background: #eef2ff;
        color: #3b47b7;
        padding: 4px 8px;
        border-radius: 999px;
        font-size: 12px;
      }}
      .form-section {{
        background: white;
        max-width: 960px;
        margin: 0 auto;
        padding: 20px;
        border-radius: 16px;
        box-shadow: 0 10px 30px rgba(31, 39, 80, 0.08);
      }}
      .field {{
        display: flex;
        flex-direction: column;
        gap: 6px;
        margin-bottom: 12px;
      }}
      input[type="text"],
      input[type="number"],
      textarea {{
        padding: 10px 12px;
        border-radius: 10px;
        border: 1px solid #d1d5e6;
        font-size: 14px;
      }}
      textarea {{
        min-height: 80px;
        resize: vertical;
      }}
      .checkbox {{
        display: flex;
        gap: 8px;
        align-items: center;
        font-size: 14px;
      }}
      .checkbox-group {{
        display: grid;
        gap: 8px;
      }}
      .actions {{
        display: flex;
        gap: 12px;
        flex-wrap: wrap;
      }}
      button {{
        background: #304ffe;
        color: white;
        border: none;
        padding: 10px 16px;
        border-radius: 999px;
        cursor: pointer;
        font-size: 14px;
      }}
      button.secondary {{
        background: #e4e7ff;
        color: #304ffe;
      }}
      .note {{
        color: #5f6481;
        font-size: 13px;
      }}
      .status {{
        margin-top: 12px;
        font-size: 14px;
        color: #1f2937;
        background: #f3f4ff;
        padding: 10px 12px;
        border-radius: 10px;
      }}
    </style>
  </head>
  <body>
    <header>
      <h1>THS 2026 年度同學會候選投票</h1>
      <p class="subtitle">多選制：可以勾選 1-3 個候選住宿，並填寫可行時間。</p>
      <p class="note">目標時間：5/1 - 5/3（或其中 2 天），以螢火蟲季為主。</p>
      <p class="note">照片為示意圖，實際房型與公共空間以業者提供為準。</p>
    </header>

    <section class="grid">
      {cards}
    </section>

    <section class="form-section">
      <form id="vote-form">
        <div class="field">
          <label for="name">Your name</label>
          <input id="name" name="name" type="text" placeholder="請填寫姓名" required />
        </div>
        <div class="field">
          <label for="people">人數</label>
          <input id="people" name="people" type="number" min="1" max="40" required />
        </div>
        <div class="field">
          <span>時間 availability</span>
          <div class="checkbox-group">
            {availability_options}
          </div>
        </div>
        <div class="field">
          <label for="note">備註</label>
          <textarea id="note" name="note" placeholder="飲食需求、交通方式、其他可行時間等"></textarea>
        </div>
        <div class="actions">
          <button type="submit">送出投票</button>
          <button type="button" class="secondary" id="reset-btn">清除</button>
          <button type="button" class="secondary" id="results-btn">查看目前結果</button>
        </div>
      </form>
      <div id="status" class="status" hidden></div>
    </section>

    <script>
      const form = document.getElementById("vote-form");
      const resetBtn = document.getElementById("reset-btn");
      const resultsBtn = document.getElementById("results-btn");
      const status = document.getElementById("status");

      const formConfig = {{
        actionUrl: "{GOOGLE_FORM_ACTION_URL}",
        resultsUrl: "{GOOGLE_FORM_RESULTS_URL}",
        fieldIds: {{
          name: "{GOOGLE_FORM_FIELDS['name']}",
          people: "{GOOGLE_FORM_FIELDS['people']}",
          candidates: "{GOOGLE_FORM_FIELDS['candidates']}",
          availability: "{GOOGLE_FORM_FIELDS['availability']}",
          note: "{GOOGLE_FORM_FIELDS['note']}"
        }}
      }};

      const candidateLabels = {{
        dongfang: "南投水里｜東方海悅輕旅",
        bobo: "台中谷關｜波波的家（BoBo House）",
        zhenmeilu: "南投埔里｜臻美蘆 Villa"
      }};

      const availabilityLabels = {{
        "apr11-12": "4/11 - 4/12（2 天 1 夜）",
        "apr18-19": "4/18 - 4/19（2 天 1 夜）",
        "apr25-26": "4/25 - 4/26（2 天 1 夜）",
        "may1-3": "5/1 - 5/3（3 天 2 夜）",
        "may1-2": "5/1 - 5/2（2 天 1 夜）",
        "may2-3": "5/2 - 5/3（2 天 1 夜）",
        "may9-10": "5/9 - 5/10（2 天 1 夜）",
        "may16-17": "5/16 - 5/17（2 天 1 夜）",
        "may23-24": "5/23 - 5/24（2 天 1 夜）",
        "may30-31": "5/30 - 5/31（2 天 1 夜）",
        "jun6-7": "6/6 - 6/7（2 天 1 夜）",
        "jun13-14": "6/13 - 6/14（2 天 1 夜）",
        "jun19-21": "6/19 - 6/21（3 天 2 夜）",
        "jun19-20": "6/19 - 6/20（2 天 1 夜）",
        "jun20-21": "6/20 - 6/21（2 天 1 夜）",
        "jun27-28": "6/27 - 6/28（2 天 1 夜）",
        "other": "其他（備註說明）"
      }};

      const getCheckedValues = (name) => {{
        return Array.from(document.querySelectorAll(`input[name="${{name}}"]:checked`))
          .map((input) => input.value);
      }};

      form.addEventListener("submit", (event) => {{
        event.preventDefault();
        const name = form.name.value.trim();
        const people = Number(form.people.value);
        const candidates = getCheckedValues("candidates");
        const availability = getCheckedValues("availability");
        const note = form.note.value.trim();

        if (!name) {{
          alert("請填寫姓名");
          return;
        }}
        if (!people || people < 1) {{
          alert("請填寫正確人數");
          return;
        }}
        if (candidates.length === 0) {{
          alert("請至少勾選一個候選住宿");
          return;
        }}
        if (availability.length === 0) {{
          alert("請至少勾選一個可行時間");
          return;
        }}

        if (formConfig.actionUrl.includes("REPLACE_ME")) {{
          alert("尚未設定 Google Form 表單網址，請先更新設定。");
          return;
        }}
        const payload = {{
          name,
          people,
          candidates: candidates.map((id) => candidateLabels[id] || id).join("、"),
          availability: availability.map((id) => availabilityLabels[id] || id).join("、"),
          note: note || "無",
        }};

        const formData = new FormData();
        formData.append(formConfig.fieldIds.name, payload.name);
        formData.append(formConfig.fieldIds.people, String(payload.people));
        formData.append(formConfig.fieldIds.candidates, payload.candidates);
        formData.append(formConfig.fieldIds.availability, payload.availability);
        formData.append(formConfig.fieldIds.note, payload.note);

        status.hidden = false;
        status.textContent = "送出中，請稍候...";

        fetch(formConfig.actionUrl, {{
          method: "POST",
          mode: "no-cors",
          body: formData
        }})
          .then(() => {{
            status.textContent = "已送出！感謝完成投票。";
            form.reset();
          }})
          .catch(() => {{
            status.textContent = "送出失敗，請稍後再試或聯絡主辦。";
          }});
      }});

      resetBtn.addEventListener("click", () => {{
        form.reset();
        status.hidden = true;
        status.textContent = "";
      }});

      resultsBtn.addEventListener("click", () => {{
        if (formConfig.resultsUrl.includes("REPLACE_ME")) {{
          alert("尚未設定 Google Form 結果網址，請先更新設定。");
          return;
        }}
        window.open(formConfig.resultsUrl, "_blank", "noopener");
      }});
    </script>
  </body>
</html>
"""


def main() -> None:
    html = build_html()
    OUTPUT_PATH.write_text(html, encoding="utf-8")
    print(f"Generated {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

