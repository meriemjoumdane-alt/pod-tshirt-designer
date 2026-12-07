# POD T-Shirt Designer (free edition)

An agent skill that researches current print-on-demand trends and produces **original, print-ready t-shirt designs** with **ready-to-paste TeePublic listings**.

No paid image API. Designs are drawn as vector SVG and rendered to transparent 300 DPI PNGs, so every file is original, editable and print-safe.

![Sample designs](examples/preview.jpg)

## What it does

1. **Researches trends**: this week's TikTok, Etsy and Amazon trends plus the seasonal calendar, ranked by profit potential with sources, example phrases, risks and selling windows.
2. **Designs**: original designs from 10 tested compositions, dark-shirt and light-shirt versions.
3. **Keeps you safe**: rules against trademarks, real people, song lyrics and policy-breaking content, plus print-safety rules for DTG printing.
4. **Exports for TeePublic**: 5000 × 5500 PNG, transparent, 300 DPI.
5. **Writes listings**: title, main tag, 14 supporting tags, description.
6. **Checks quality**: an automatic QC script plus a visual preview sheet.

## Install

**Claude Code**: copy the `pod-tshirt-designer` folder into `~/.claude/skills/`.
**Claude.ai**: zip the folder and upload it as a custom skill in Settings (where skills are available on your plan).
**Other agents that read SKILL.md**: place the folder in that agent's skills directory.

Requirements: Python 3.9+, Pillow (`pip install pillow`) and `rsvg-convert` (`apt install librsvg2-bin` or `brew install librsvg`).

```bash
python3 scripts/lib.py --install-fonts   # open-licence Google Fonts into ~/.fonts
python3 scripts/example.py out/          # two sample designs
python3 scripts/qc.py out/               # checks + preview_sheet.jpg
```

## Use

- "What print-on-demand trends are selling in the US this week?"
- "Design 3 shirts for the padel niche, dark and light versions."
- "Make two Valentine's designs for cat lovers with TeePublic listings."

## ⭐ Pro edition

Selling on more than one platform, or want to go faster? **POD T-Shirt Designer PRO** adds:

| | Free | **Pro** |
|---|:---:|:---:|
| Trend research, safety and print rules, QC | ✓ | ✓ |
| TeePublic export and listings | ✓ | ✓ |
| Amazon Merch on Demand, Redbubble, Etsy (sizes, fields, limits, CSVs) | | ✓ |
| Ready-coded layouts | 2 | **35** |
| Gallery script (renders every layout) | | ✓ |
| 2027 US selling calendar with upload-by dates | | ✓ |
| Niche bank: 45 niches × 3 original phrases | | ✓ |
| Listing templates + 14-tag formula | | ✓ |
| One-command packager: ZIP, CSVs, upload page with Copy buttons | | ✓ |

👉 **Get Pro:** [POD T-Shirt Designer PRO](https://meriemdesignstudio.gumroad.com/l/hymam)

## Files

```
pod-tshirt-designer/
├── SKILL.md                    workflow, rules and quality checks
├── references/
│   ├── platforms.md            TeePublic specs and listing rules
│   └── compositions.md         10 tested layouts
├── scripts/
│   ├── lib.py                  SVG helpers, two layouts, export
│   ├── qc.py                   automatic checks + preview sheet
│   └── example.py              two sample designs
└── examples/preview.jpg
```

## Notes

- Platform rules change. Specs were checked in December 2026; the skill tells the agent to trust newer sources when they disagree.
- You are responsible for what you upload. The skill helps avoid trademarks and policy issues but is not legal advice.

## License

MIT. See [LICENSE](LICENSE).

---

## بالعربية

مهارة مجانية للوكلاء الذكيين: تبحث عن تراندات الطباعة عند الطلب في السوق الأمريكية، وتصمم تيشيرتات أصلية جاهزة للطباعة، مع العنوان والوسوم والوصف لمنصة **TeePublic**.

- لا تحتاج أي خدمة مدفوعة: التصاميم ترسم كرسومات متجهة ثم تصدَّر PNG بخلفية شفافة و300 DPI.
- فيها 10 تركيبات بصرية مجرَّبة، وقواعد تحميك من العلامات التجارية ومخالفات سياسات المنصات.

**النسخة الاحترافية** تضيف أمازون Merch وRedbubble وEtsy، و35 تصميماً قالبياً جاهزاً، وتقويم المواسم الأمريكية لسنة 2027، وبنك 45 نيش بعبارات أصلية، وأداة تجهيز ملفات الرفع بأمر واحد [النسخة الاحترافية](https://meriemdesignstudio.gumroad.com/l/hymam)
صممها: Meriem Design Studio
