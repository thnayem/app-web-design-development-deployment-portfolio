# CMW Website Asset Manifest

This manifest lists the relative asset paths referenced by the newer homepage source. It is a checklist, not proof that every binary asset has been committed or verified.

## Brand and corporate media

| Asset path | Purpose |
|---|---|
| `media/brands/cmw-logo.png` | Header brand logo |
| `media/corporate/motors-banner.mp4` | Main brand video banner |

## Model lead images

| Asset path | Model |
|---|---|
| `media/models/srt7/01-lead.jpg` | Keren SRT7 |
| `media/models/lemon/01-lead.jpg` | Keren Lemon |
| `media/models/srt5/01-lead.jpg` | Keren SRT5 |
| `media/models/stardust/01-lead.jpg` | Keren Stardust |
| `media/models/lujia-3-wheeler/01-lead.jpg` | Lujia GTS 3-Wheeler |
| `media/models/jinpeng-compact-ev/01-lead.jpg` | Jinpeng Lingbox (EC01) |
| `media/models/sunlong-u8/01-lead.jpg` | Sunlong U8 Van |

## Before committing media

- Confirm each file is the approved final asset.
- Confirm permission to publish each brand and product image/video.
- Check that no private or internal information is visible in the media.
- Optimize images and video for web delivery.
- Prefer a poster image and sensible video loading behavior on mobile.
- Check file sizes and ensure the repository does not accumulate duplicate exports.
- Preserve the exact case-sensitive relative paths used by the HTML.

The source file was captured separately from the live hosting directory. The binary contents of the `media/` folder were not available in the source snapshot used to prepare this documentation; do not treat this manifest as confirmation that those files are already in Git.
